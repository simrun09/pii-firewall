from pii_firewall.checksums import is_valid_verhoeff, verhoeff_check_digit
from pii_firewall.checksums import luhn_check_digit, is_valid_luhn

def test_known_example_check_digit():
    assert verhoeff_check_digit("236") == "3"


def test_known_example_is_valid():
    assert is_valid_verhoeff("2363") is True


def test_wrong_last_digit_is_invalid():
    assert is_valid_verhoeff("2364") is False


def test_swapped_digits_are_caught():
    assert is_valid_verhoeff("3263") is False


def test_check_digit_always_makes_a_valid_number():
    for start in ["1234567890", "98765432101", "55555"]:
        full = start + verhoeff_check_digit(start)
        assert is_valid_verhoeff(full) is True


def test_luhn_textbook_example_is_valid():
    assert is_valid_luhn("79927398713") is True


def test_luhn_textbook_example_check_digit():
    assert luhn_check_digit("7992739871") == "3"


def test_luhn_published_test_card_is_valid():
    assert is_valid_luhn("4111111111111111") is True


def test_luhn_wrong_last_digit_is_invalid():
    assert is_valid_luhn("4111111111111112") is False