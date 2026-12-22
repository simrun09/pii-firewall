import time

from fastapi import FastAPI

app = FastAPI()
RECEIVED = []  # every request this fake AI has received, so we can inspect them


@app.post("/v1/chat/completions")
def chat_completions(request: dict):
    RECEIVED.append(request)
    last_message = request["messages"][-1]["content"]
    return {
        "id": f"fake-{len(RECEIVED)}",
        "object": "chat.completion",
        "created": int(time.time()),
        "model": request.get("model", "fake-model"),
        "choices": [
            {
                "index": 0,
                "message": {"role": "assistant", "content": f"I received: {last_message}"},
                "finish_reason": "stop",
            }
        ],
    }


@app.get("/received")
def received():
    return RECEIVED