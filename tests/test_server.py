import pytest
from fastapi.testclient import TestClient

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