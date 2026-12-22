from pii_firewall.coatcheck import Vault, normalize
from pii_firewall.detector import detect
from pii_firewall.fresh_cases import fresh_cases
from pii_firewall.hand_cases import hand_cases
from pii_firewall.scorecard import load_cases
import time
import pytest


def hide_text(text):
    return Vault().hide(text, detect(text), "test")


def test_single_phone():
    assert hide_text("Call 9876543210 now") == "Call <PHONE_1> now"


def test_two_phones_numbered_in_reading_order():
    assert hide_text("Call 9876543210 or 8765432109") == "Call <PHONE_1> or <PHONE_2>"


def test_same_value_gets_same_placeholder():
    assert hide_text("Call 9876543210, again 9876543210") == "Call <PHONE_1>, again <PHONE_1>"


def test_each_type_counts_separately():
    assert hide_text("Call 9876543210 or mail a.b@gmail.com") == "Call <PHONE_1> or mail <EMAIL_1>"


def test_numbering_continues_across_messages():
    vault = Vault()
    first = "Call 9876543210"
    second = "Also 8765432109 and 9876543210"
    assert vault.hide(first, detect(first), "chat") == "Call <PHONE_1>"
    assert vault.hide(second, detect(second), "chat") == "Also <PHONE_2> and <PHONE_1>"


def test_ai_reply_is_restored_with_values_from_earlier_messages():
    vault = Vault()
    message = "Remind 9876543210 about the EMI"
    vault.hide(message, detect(message), "chat")
    assert vault.restore("Done, reminded <PHONE_1>.", "chat") == "Done, reminded 9876543210."


def test_sessions_are_kept_separate():
    vault = Vault()
    a = "Call 9876543210"
    b = "Call 7012345689"
    vault.hide(a, detect(a), "user-A")
    vault.hide(b, detect(b), "user-B")
    assert vault.restore("<PHONE_1>", "user-A") == "9876543210"
    assert vault.restore("<PHONE_1>", "user-B") == "7012345689"


def test_unknown_session_restores_nothing():
    vault = Vault()
    a = "Call 9876543210"
    vault.hide(a, detect(a), "user-A")
    assert vault.restore("<PHONE_1>", "someone-else") == "<PHONE_1>"


def test_restore_gives_back_the_exact_original_for_every_test_message():
    texts = []
    for case in load_cases("data/test_cases.jsonl") + hand_cases() + fresh_cases():
        texts.append(case["text"])

    vault = Vault()
    for number, text in enumerate(texts):
        session_id = f"message-{number}"
        hidden = vault.hide(text, detect(text), session_id)
        assert vault.restore(hidden, session_id) == text, text


def test_vault_survives_a_restart(tmp_path):
    db_file = tmp_path / "vault.db"
    message = "Remind 9876543210 about the EMI"

    first_run = Vault(db_file)
    first_run.hide(message, detect(message), "chat")

    after_restart = Vault(db_file)
    assert after_restart.restore("Called <PHONE_1>.", "chat") == "Called 9876543210."


def test_inactive_conversations_are_forgotten():
    vault = Vault()
    message = "Call 9876543210"
    vault.hide(message, detect(message), "chat")

    two_hours_later = time.time() + 2 * 60 * 60
    vault.forget_inactive(60 * 60, now=two_hours_later)

    assert vault.restore("<PHONE_1>", "chat") == "<PHONE_1>"


def test_active_conversations_are_kept():
    vault = Vault()
    message = "Call 9876543210"
    vault.hide(message, detect(message), "chat")

    vault.forget_inactive(60 * 60)

    assert vault.restore("<PHONE_1>", "chat") == "9876543210"


@pytest.mark.parametrize("kind, value, expected", [
    ("PHONE", "9876543210", "9876543210"),
    ("PHONE", "98765 43210", "9876543210"),
    ("PHONE", "+91 98765 43210", "9876543210"),
    ("PHONE", "(+91) 98765 43210", "9876543210"),
    ("PHONE", "09876543210", "9876543210"),
    ("AADHAAR", "2345-6789-0123", "234567890123"),
    ("CARD", "4111 1111 1111 1111", "4111111111111111"),
    ("EMAIL", "A.B@Gmail.com", "a.b@gmail.com"),
    ("PAN", "abcpk1234d", "ABCPK1234D"),
])
def test_normalize(kind, value, expected):
    assert normalize(kind, value) == expected


def test_same_number_in_two_formats_gets_one_placeholder():
    assert hide_text("Call 9876543210 or 98765 43210") == "Call <PHONE_1> or <PHONE_1>"


def test_same_number_across_messages_in_different_formats():
    vault = Vault()
    first = "Call 98765 43210"
    second = "Did you call +91 9876543210?"
    vault.hide(first, detect(first), "chat")
    assert vault.hide(second, detect(second), "chat") == "Did you call <PHONE_1>?"


def test_restore_uses_the_first_spelling():
    vault = Vault()
    first = "Call 98765 43210"
    second = "Did you call +91 9876543210?"
    vault.hide(first, detect(first), "chat")
    vault.hide(second, detect(second), "chat")
    assert vault.restore("Called <PHONE_1>.", "chat") == "Called 98765 43210."