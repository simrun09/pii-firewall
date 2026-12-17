import pytest

from pii_firewall.detector import find_phones


def test_finds_plain_number():
    assert find_phones("Call me at 9876543210 tomorrow") == [
        {"type": "PHONE", "start": 11, "end": 21, "text": "9876543210"}
    ]


def test_returns_empty_list_when_no_number():
    assert find_phones("No number here") == []


def test_finds_two_numbers():
    findings = find_phones("Call 9876543210 or 8765432109")
    assert len(findings) == 2
    assert findings[0]["text"] == "9876543210"
    assert findings[1]["text"] == "8765432109"


@pytest.mark.xfail(reason="Numbers with spaces not handled yet")
def test_finds_number_with_spaces():
    assert find_phones("Call me at 98765 43210") == [
        {"type": "PHONE", "start": 11, "end": 22, "text": "98765 43210"}
    ]


@pytest.mark.xfail(reason="Grabs the 9 from +91")
def test_finds_number_with_country_code():
    assert find_phones("Call +919922043755 now") == [
        {"type": "PHONE", "start": 5, "end": 18, "text": "+919922043755"}
    ]


@pytest.mark.xfail(reason="Finds a phone inside a longer order ID")
def test_ignores_long_order_ids():
    assert find_phones("Your order 784930217465 has shipped.") == []