import pytest

from pii_firewall.detector import detect, overlaps
from pii_firewall.checksums import verhoeff_check_digit 
from pii_firewall.data_factory import make_aadhaar, make_card, make_upi


def test_finds_plain_number():
    assert detect("Call me at 9876543210 tomorrow") == [
        {"type": "PHONE", "start": 11, "end": 21, "text": "9876543210"}
    ]


def test_returns_empty_list_when_no_number():
    assert detect("No number here") == []


def test_finds_two_numbers():
    findings = detect("Call 9876543210 or 8765432109")
    assert len(findings) == 2
    assert findings[0]["text"] == "9876543210"
    assert findings[1]["text"] == "8765432109"


def test_finds_number_with_spaces():
    assert detect("Call me at 98765 43210") == [
        {"type": "PHONE", "start": 11, "end": 22, "text": "98765 43210"}
    ]


def test_finds_number_with_country_code():
    assert detect("Call +919922043755 now") == [
        {"type": "PHONE", "start": 5, "end": 18, "text": "+919922043755"}
    ]


def test_ignores_long_order_ids():
    assert detect("Your order 784930217465 has shipped.") == []


def test_finds_email():
    assert detect("Mail me at test.user@gmail.com today") == [
        {"type": "EMAIL", "start": 11, "end": 30, "text": "test.user@gmail.com"}
    ]


def test_email_at_end_of_sentence_leaves_the_full_stop():
    findings = detect("Write to help.desk@example.in.")
    assert findings[0]["text"] == "help.desk@example.in"


def test_finds_pan():
    assert detect("My PAN is ABCPK1234D for KYC") == [
        {"type": "PAN", "start": 10, "end": 20, "text": "ABCPK1234D"}
    ]


def test_finds_company_pan():
    assert detect("Company PAN AAACR5055K")[0]["text"] == "AAACR5055K"


def test_ignores_pan_inside_longer_code():
    assert detect("Code XABCPK1234DX is invalid") == []


def test_ignores_the_word_pan():
    assert detect("PAN card applications open on Monday.") == []


def test_findings_are_in_text_order():
    findings = detect("PAN ABCPK1234D, call 9876543210")
    assert findings[0]["type"] == "PAN"
    assert findings[1]["type"] == "PHONE"


def test_finds_valid_aadhaar_numbers():
    for _ in range(100):
        aadhaar = make_aadhaar()
        findings = detect(f"Aadhaar {aadhaar} is linked")
        assert findings[0]["type"] == "AADHAAR"
        assert findings[0]["text"] == aadhaar


def test_ignores_12_digits_with_wrong_check_digit():
    aadhaar = make_aadhaar().replace(" ", "")
    wrong_last = str((int(aadhaar[-1]) + 1) % 10)
    broken = aadhaar[:-1] + wrong_last
    assert detect(f"Number {broken} here") == []


def test_plus91_number_is_phone_not_aadhaar():
    digits = "91987654321"
    number = "+" + digits + verhoeff_check_digit(digits)
    findings = detect(f"Call {number} now")
    assert len(findings) == 1
    assert findings[0]["type"] == "PHONE"


def test_finds_published_test_card():
    assert detect("Pay with 4111 1111 1111 1111 today") == [
        {"type": "CARD", "start": 9, "end": 28, "text": "4111 1111 1111 1111"}
    ]


def test_ignores_16_digits_with_wrong_check_digit():
    assert detect("Ref 4111111111111112 noted") == []


def test_generated_cards_are_found_alone():
    for _ in range(200):
        card = make_card()
        findings = detect(f"Card {card} used")
        assert len(findings) == 1, findings
        assert findings[0]["type"] == "CARD"



def test_overlapping_ranges():
    assert overlaps({"start": 0, "end": 10}, {"start": 5, "end": 15}) is True


def test_touching_ranges_do_not_overlap():
    assert overlaps({"start": 0, "end": 5}, {"start": 5, "end": 10}) is False


def test_email_containing_phone_is_one_email():
    findings = detect("Mail rahul9876543210@gmail.com now")
    assert len(findings) == 1
    assert findings[0]["type"] == "EMAIL"


def test_separate_findings_are_all_kept():
    findings = detect("Call 9876543210, PAN ABCPK1234D")
    assert len(findings) == 2


def test_finds_upi_with_name():
    assert detect("Pay to rahul.s@okaxis today") == [
        {"type": "UPI", "start": 7, "end": 21, "text": "rahul.s@okaxis"}
    ]


def test_upi_at_end_of_sentence():
    assert detect("My UPI is priya@paytm.")[0]["text"] == "priya@paytm"


def test_upi_with_phone_number_is_one_upi():
    findings = detect("Send to 9876543210@ybl")
    assert len(findings) == 1
    assert findings[0]["type"] == "UPI"


def test_email_is_not_upi():
    findings = detect("Mail test.user@gmail.com")
    assert len(findings) == 1
    assert findings[0]["type"] == "EMAIL"


def test_generated_upi_ids_are_found_alone():
    for _ in range(100):
        upi = make_upi()
        findings = detect(f"UPI {upi} please")
        assert len(findings) == 1, findings
        assert findings[0]["type"] == "UPI"

def test_finds_phone_with_bracketed_country_code():
    assert detect("Call (+91) 98123 45670 now")[0]["text"] == "(+91) 98123 45670"


def test_finds_phone_with_91_and_space():
    assert detect("Call 91 87654 32109 now")[0]["text"] == "91 87654 32109"


def test_finds_aadhaar_with_hyphens():
    digits = make_aadhaar().replace(" ", "")
    hyphenated = digits[:4] + "-" + digits[4:8] + "-" + digits[8:]
    assert detect(f"Aadhaar {hyphenated} ok")[0]["text"] == hyphenated