import pytest
from fastapi.testclient import TestClient
from openai import OpenAI

import pii_firewall.server as server
from pii_firewall.coatcheck import Vault
from pii_firewall.fake_ai import RECEIVED
from pii_firewall.fake_ai import app as fake_ai_app

fake_ai = TestClient(fake_ai_app)


def forward_to_fake_ai(safe_request):
    return fake_ai.post("/v1/chat/completions", json=safe_request).json()


@pytest.fixture
def firewall(monkeypatch):
    monkeypatch.setattr(server, "vault", Vault())
    monkeypatch.setattr(server, "forward_to_ai", forward_to_fake_ai)
    return TestClient(server.app)


def send(firewall, content):
    response = firewall.post(
        "/v1/chat/completions",
        json={"model": "test", "messages": [{"role": "user", "content": content}]},
    )
    return response.json()["choices"][0]["message"]["content"]


def test_ai_only_sees_placeholders(firewall):
    send(firewall, "Call 9876543210")
    assert RECEIVED[-1]["messages"][-1]["content"] == "Call <PHONE_1>"


def test_user_gets_real_values_back(firewall):
    assert send(firewall, "Call 9876543210") == "I received: Call 9876543210"


def test_message_without_personal_data_passes_unchanged(firewall):
    send(firewall, "What is the capital of France?")
    assert RECEIVED[-1]["messages"][-1]["content"] == "What is the capital of France?"


def test_model_name_is_passed_through(firewall):
    send(firewall, "Hello")
    assert RECEIVED[-1]["model"] == "test"


def test_numbering_stays_consistent_across_a_conversation(firewall):
    firewall.post("/v1/chat/completions", json={
        "model": "test",
        "messages": [{"role": "user", "content": "Call 9876543210"}],
    })
    firewall.post("/v1/chat/completions", json={
        "model": "test",
        "messages": [
            {"role": "user", "content": "Call 9876543210"},
            {"role": "assistant", "content": "I received: Call 9876543210"},
            {"role": "user", "content": "Also call 8765432109"},
        ],
    })
    ai_saw = RECEIVED[-1]["messages"]
    assert ai_saw[0]["content"] == "Call <PHONE_1>"
    assert ai_saw[1]["content"] == "I received: Call <PHONE_1>"
    assert ai_saw[2]["content"] == "Also call <PHONE_2>"


def test_nothing_is_kept_after_a_request(firewall):
    send(firewall, "Call 9876543210")
    (rows,) = server.vault.db.execute("SELECT COUNT(*) FROM mappings").fetchone()
    assert rows == 0


def test_two_users_get_their_own_numbers_back(firewall):
    assert send(firewall, "Call 9876543210") == "I received: Call 9876543210"
    assert send(firewall, "Call 7012345689") == "I received: Call 7012345689"


def test_messages_without_text_pass_through(firewall):
    firewall.post("/v1/chat/completions", json={
        "model": "test",
        "messages": [
            {"role": "assistant", "content": None},
            {"role": "user", "content": "Hello"},
        ],
    })
    assert RECEIVED[-1]["messages"][0]["content"] is None


def test_works_with_the_official_openai_library(firewall):
    client = OpenAI(base_url="http://testserver/v1", api_key="test", http_client=firewall)
    response = client.chat.completions.create(
        model="demo",
        messages=[{"role": "user", "content": "Call 98765 43210, PAN ABCPK1234D"}],
    )
    assert response.choices[0].message.content == "I received: Call 98765 43210, PAN ABCPK1234D"
    assert RECEIVED[-1]["messages"][-1]["content"] == "Call <PHONE_1>, PAN <PAN_1>"