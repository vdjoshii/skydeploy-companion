# backend/aws_handlers.py
import boto3
import json
import botocore

s3 = boto3.client("s3")

# ---------- CREATE BUCKET ----------
def create_s3_bucket(bucket_name, region=None):
    try:
        if region and region != "us-east-1":
            s3.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={"LocationConstraint": region}
            )
        else:
            s3.create_bucket(Bucket=bucket_name)

        return {
            "message": f"Bucket '{bucket_name}' created successfully.",
            "bucket": bucket_name
        }

    except botocore.exceptions.ClientError as e:
        return {"error": str(e)}

# ---------- LIST BUCKETS ----------
def list_s3_buckets():
    try:
        resp = s3.list_buckets()
        buckets = [b["Name"] for b in resp.get("Buckets", [])]
        return {"buckets": buckets}
    except Exception as e:
        return {"error": str(e)}

# ---------- PREPARE STATIC WEBSITE ----------
def prepare_s3_website(bucket_name):
    try:
        # Public read policy
        policy = {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Sid": "AllowPublicRead",
                    "Effect": "Allow",
                    "Principal": "*",
                    "Action": ["s3:GetObject"],
                    "Resource": f"arn:aws:s3:::{bucket_name}/*"
                }
            ]
        }

        # Attach policy
        s3.put_bucket_policy(
            Bucket=bucket_name,
            Policy=json.dumps(policy)
        )

        # Enable static site hosting
        s3.put_bucket_website(
            Bucket=bucket_name,
            WebsiteConfiguration={
                "IndexDocument": {"Suffix": "index.html"},
                "ErrorDocument": {"Key": "error.html"}
            }
        )

        return {
            "message": f"Bucket '{bucket_name}' is now configured for static website hosting.",
            "bucket": bucket_name
        }

    except Exception as e:
        return {"error": str(e)}
