from pii_firewall.coatcheck import Vault
from pii_firewall.detector import detect
from pii_firewall.fresh_cases import fresh_cases
from pii_firewall.hand_cases import hand_cases
from pii_firewall.scorecard import load_cases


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