from pii_firewall.hand_cases import HAND_CASES, hand_cases


def test_all_hand_cases_load():
    assert len(hand_cases()) == len(HAND_CASES)


def test_each_value_appears_exactly_once():
    for text, items in HAND_CASES:
        for kind, value in items:
            assert text.count(value) == 1, (text, value)