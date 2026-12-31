import json
import os
import time

from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()
RECEIVED = []  # every request this fake AI has received, so we can inspect them
CHUNK_SIZE = 4  # small and awkward on purpose, so placeholders get split
DELAY = float(os.environ.get("FAKE_AI_DELAY", "0"))  # seconds between chunks


def make_chunk(reply_id, model, delta, finish_reason=None):
    return {
        "id": reply_id,
        "object": "chat.completion.chunk",
        "created": int(time.time()),
        "model": model,
        "choices": [{"index": 0, "delta": delta, "finish_reason": finish_reason}],
    }


def stream_reply(reply_id, model, text):
    first = make_chunk(reply_id, model, {"role": "assistant", "content": ""})
    yield f"data: {json.dumps(first)}\n\n"

    for start in range(0, len(text), CHUNK_SIZE):
        piece = text[start:start + CHUNK_SIZE]
        time.sleep(DELAY)
        yield f"data: {json.dumps(make_chunk(reply_id, model, {'content': piece}))}\n\n"

    last = make_chunk(reply_id, model, {}, "stop")
    yield f"data: {json.dumps(last)}\n\n"
    yield "data: [DONE]\n\n"


@app.post("/v1/chat/completions")
def chat_completions(request: dict):
    RECEIVED.append(request)
    last_message = request["messages"][-1]["content"]
    reply_text = f"I received: {last_message}"
    reply_id = f"fake-{len(RECEIVED)}"
    model = request.get("model", "fake-model")

    if request.get("stream"):
        return StreamingResponse(
            stream_reply(reply_id, model, reply_text),
            media_type="text/event-stream",
        )

    return {
        "id": reply_id,
        "object": "chat.completion",
        "created": int(time.time()),
        "model": model,
        "choices": [
            {
                "index": 0,
                "message": {"role": "assistant", "content": reply_text},
                "finish_reason": "stop",
            }
        ],
    }


@app.get("/received")
def received():
    return RECEIVED