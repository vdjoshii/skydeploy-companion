# backend/app.py
import os
import json
import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
import boto3
import botocore

# Import interpreter + handlers
try:
    from interpreter import handle_message
    import aws_handlers
except Exception as e:
    handle_message = None
    aws_handlers = None
    import_error_msg = str(e)

app = Flask(__name__)
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("skydeploy-backend")

REGION = os.environ.get("AWS_REGION", "us-east-1")

# S3 client (used for upload endpoint)
s3_client = boto3.client("s3", region_name=REGION)


# =====================================================
# API ENDPOINT: Handle chat messages from frontend
# =====================================================
@app.route("/api/message", methods=["POST"])
def api_message():
    if handle_message is None:
        logger.error("Interpreter import error: %s", import_error_msg)
        return jsonify({"ok": False, "error": "Backend setup incomplete. Missing interpreter."}), 500

    data = request.get_json(silent=True)
    if not data or "message" not in data:
        return jsonify({"ok": False, "error": "Missing 'message' field."}), 400

    user_text = data["message"]
    logger.info("Received command: %s", user_text)

    try:
        result = handle_message(user_text)

        # Guarantee a dict format
        if not isinstance(result, dict):
            result = {"ok": True, "result": result}

        return jsonify(result)

    except Exception as e:
        logger.exception("Error handling message")
        return jsonify({"ok": False, "error": str(e)}), 500


# =====================================================
# API ENDPOINT: Upload website files (HTML/CSS/JS/images)
# =====================================================
@app.route("/upload-files", methods=["POST"])
def upload_files():
    if "files" not in request.files:
        return jsonify({"error": "No files provided."}), 400

    files = request.files.getlist("files")
    bucket_name = request.form.get("bucketName")

    if not bucket_name:
        return jsonify({"error": "Bucket name is required."}), 400
    if not files or files[0].filename == "":
        return jsonify({"error": "No selected files."}), 400

    uploaded_count = 0
    errors = []

    for file in files:
        try:
            # minimal content type detection
            filename = file.filename.lower()
            content_type = "application/octet-stream"
            if filename.endswith(".html"):
                content_type = "text/html"
            elif filename.endswith(".css"):
                content_type = "text/css"
            elif filename.endswith(".js"):
                content_type = "application/javascript"
            elif filename.endswith((".png", ".jpg", ".jpeg", ".gif", ".svg")):
                ext = filename.split(".")[-1]
                content_type = f"image/{'jpeg' if ext == 'jpg' else ext}"

            s3_client.upload_fileobj(
                Fileobj=file,
                Bucket=bucket_name,
                Key=file.filename,
                ExtraArgs={"ContentType": content_type}
            )
            uploaded_count += 1

        except Exception as e:
            errors.append(f"Failed to upload {file.filename}: {str(e)}")
            logger.error("Upload error: %s", e)

    if errors:
        return jsonify({
            "message": f"Uploaded {uploaded_count} files, but some errors occurred.",
            "errors": errors
        }), 500

    return jsonify({"message": f"Successfully uploaded {uploaded_count} files to {bucket_name}."}), 200


# =====================================================
# Health Check
# =====================================================
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "SkyDeploy Companion backend"})


# =====================================================
# Run Backend
# =====================================================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    logger.info(f"SkyDeploy Backend running on port {port}")
    app.run(host="0.0.0.0", port=port, debug=True)
