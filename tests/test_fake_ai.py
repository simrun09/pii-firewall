from fastapi.testclient import TestClient
import json

from pii_firewall.fake_ai import RECEIVED, app

client = TestClient(app)


def ask(content):
    return client.post(
        "/v1/chat/completions",
        json={"model": "test", "messages": [{"role": "user", "content": content}]},
    )


def test_fake_ai_answers_ok():
    assert ask("Hello").status_code == 200


def test_fake_ai_echoes_the_last_message():
    reply = ask("Hello there").json()
    assert reply["choices"][0]["message"]["content"] == "I received: Hello there"


def test_fake_ai_records_what_it_received():
    ask("Remember this")
    assert RECEIVED[-1]["messages"][-1]["content"] == "Remember this"

def stream_pieces(content):
    response = client.post(
        "/v1/chat/completions",
        json={"model": "test", "stream": True, "messages": [{"role": "user", "content": content}]},
    )
    pieces = []
    for line in response.text.splitlines():
        if line.startswith("data: ") and line != "data: [DONE]":
            chunk = json.loads(line[len("data: "):])
            piece = chunk["choices"][0]["delta"].get("content")
            if piece:
                pieces.append(piece)
    return response, pieces


def test_streamed_pieces_add_up_to_the_full_reply():
    response, pieces = stream_pieces("Hello there")
    assert "".join(pieces) == "I received: Hello there"


def test_stream_ends_with_done():
    response, pieces = stream_pieces("Hello")
    assert response.text.strip().endswith("data: [DONE]")


def test_stream_splits_placeholders_into_pieces():
    response, pieces = stream_pieces("Call <PHONE_1>")
    for piece in pieces:
        assert "<PHONE_1>" not in piece