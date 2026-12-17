from pii_firewall.data_factory import make_case, make_trick_case
import pytest

@pytest.mark.parametrize("kind", ["PHONE", "EMAIL", "PAN"])
def test_positions_point_at_the_planted_value(kind):
    for _ in range(200):
        case = make_case(kind)
        finding = case["expected"][0]
        assert case["text"][finding["start"]:finding["end"]] == finding["text"]
        assert finding["type"] == kind



def test_trick_cases_expect_nothing():
    for _ in range(50):
        case = make_trick_case()
        assert case["expected"] == []