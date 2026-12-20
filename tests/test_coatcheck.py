from pii_firewall.coatcheck import hide, restore
from pii_firewall.detector import detect
from pii_firewall.fresh_cases import fresh_cases
from pii_firewall.hand_cases import hand_cases
from pii_firewall.scorecard import load_cases


def hide_text(text):
    hidden, mapping = hide(text, detect(text))
    return hidden


def test_single_phone():
    assert hide_text("Call 9876543210 now") == "Call <PHONE_1> now"


def test_two_phones_numbered_in_reading_order():
    assert hide_text("Call 9876543210 or 8765432109") == "Call <PHONE_1> or <PHONE_2>"


def test_same_value_gets_same_placeholder():
    assert hide_text("Call 9876543210, again 9876543210") == "Call <PHONE_1>, again <PHONE_1>"


def test_each_type_counts_separately():
    assert hide_text("Call 9876543210 or mail a.b@gmail.com") == "Call <PHONE_1> or mail <EMAIL_1>"


def test_restore_gives_back_the_exact_original_for_every_test_message():
    texts = []
    for case in load_cases("data/test_cases.jsonl") + hand_cases() + fresh_cases():
        texts.append(case["text"])

    for text in texts:
        hidden, mapping = hide(text, detect(text))
        assert restore(hidden, mapping) == text, text