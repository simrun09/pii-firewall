from fastapi.testclient import TestClient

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