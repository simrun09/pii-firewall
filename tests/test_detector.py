from pii_firewall.detector import find_phone
import pytest

def test_finds_plain_number():
    assert find_phone("Call me at 9876543210 tomorrow") == "9876543210"


def test_returns_none_when_no_number():
    assert find_phone("No number here") is None


@pytest.mark.xfail(reason="Numbers with spaces not handled yet - fix in Module 2")
def test_finds_number_with_spaces():
    assert find_phone("Call me at 98765 43210") == "98765 43210"


@pytest.mark.xfail(reason="Grabs the 9 from +91 - fix in Module 2")
def test_finds_number_with_country_code():
    assert find_phone("Call +919922043755 now") == "+919922043755"


@pytest.mark.xfail(reason="Finds a phone inside a longer order ID - fix in Module 2")
def test_ignores_long_order_ids():
    assert find_phone("Your order 784930217465 has shipped.") is None