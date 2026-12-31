import os
import uuid

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI

from pii_firewall.coatcheck import Vault
from pii_firewall.detector import detect

load_dotenv()  # read settings from the .env file, if there is one

UPSTREAM_URL = os.environ.get("UPSTREAM_URL", "http://localhost:8001/v1")
UPSTREAM_API_KEY = os.environ.get("UPSTREAM_API_KEY", "")
UPSTREAM_MODEL = os.environ.get("UPSTREAM_MODEL", "")

app = FastAPI()
vault = Vault(os.environ.get("VAULT_PATH", "vault.db"))
LAST_SENT = {}  # the last safe request sent to the AI. Placeholders only, never real values


def forward_to_ai(safe_request):
    body = dict(safe_request)
    if UPSTREAM_MODEL:
        body["model"] = UPSTREAM_MODEL

    headers = {}
    if UPSTREAM_API_KEY:
        headers["Authorization"] = f"Bearer {UPSTREAM_API_KEY}"

    LAST_SENT.clear()
    LAST_SENT.update(body)

    response = httpx.post(
        f"{UPSTREAM_URL}/chat/completions",
        json=body,
        headers=headers,
        timeout=180,
    )
    response.raise_for_status()
    return response.json()


@app.get("/debug/last-sent")
def last_sent():
    return LAST_SENT


@app.post("/v1/chat/completions")
def chat_completions(request: dict):
    session_id = str(uuid.uuid4())  # brand new and random, for this request only

    try:
        # 1. Hide personal data in every message of the conversation
        safe_messages = []
        for message in request["messages"]:
            safe_message = dict(message)
            text = message.get("content")
            if isinstance(text, str):
                safe_message["content"] = vault.hide(text, detect(text), session_id)
            safe_messages.append(safe_message)

        safe_request = dict(request)
        safe_request["messages"] = safe_messages

        # 2. Send the safe version to the AI
        reply = forward_to_ai(safe_request)

        # 3. Put the real values back into the AI's answer
        for choice in reply["choices"]:
            content = choice["message"].get("content")
            if isinstance(content, str):
                choice["message"]["content"] = vault.restore(content, session_id)

        return reply
    finally:
        vault.forget_session(session_id)  # 4. keep nothing afterwards