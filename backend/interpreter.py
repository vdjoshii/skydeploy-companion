# backend/interpreter.py
import re
from aws_handlers import (
    create_s3_bucket,
    list_s3_buckets,
    prepare_s3_website
)

# ---- INTENT DEFINITIONS ----
INTENTS = [
    {
        "name": "create_bucket",
        "pattern": re.compile(r"(create|make).{0,20}bucket\s+(named\s+)?([a-z0-9\-\.\_]+)", re.I),
        "handler": lambda m: create_s3_bucket(m.group(3))
    },
    {
        "name": "list_buckets",
        "pattern": re.compile(r"(list|show).{0,10}buckets", re.I),
        "handler": lambda m: list_s3_buckets()
    },
    {
        "name": "prepare_bucket",
        "pattern": re.compile(r"(prepare|host|deploy).{0,30}bucket\s+(named\s+)?([a-z0-9\-\.\_]+)", re.I),
        "handler": lambda m: prepare_s3_website(m.group(3))
    }
]

# ---- MAIN INTERPRETER FUNCTION ----
def handle_message(text: str):
    """
    Processes the user command and returns:
    { "ok": True, "result": {...} }
    OR
    { "ok": False, "error": "..." }
    """
    if not text or not text.strip():
        return {"ok": False, "error": "Empty command received."}

    text = text.strip()

    # Try each defined intent
    for intent in INTENTS:
        match = intent["pattern"].search(text)
        if match:
            try:
                result = intent["handler"](match)
                return {"ok": True, "result": result}
            except Exception as e:
                return {"ok": False, "error": str(e)}

    # No intent matched
    return {
        "ok": False,
        "error": "Sorry, I didn't understand that. Try commands like:\n"
                 "- create bucket my-demo\n"
                 "- list buckets\n"
                 "- prepare bucket my-demo for hosting"
    }
