import pytest
from pii_firewall.data_factory import TRICK_SENTENCES, build_cases, make_case, make_trick_case



@pytest.mark.parametrize("kind", ["PHONE", "EMAIL", "PAN", "AADHAAR", "CARD", "UPI"])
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


def test_same_seed_gives_same_cases():
    assert build_cases(seed=1) == build_cases(seed=1)


def test_dataset_has_200_cases():
    assert len(build_cases()) == 200


def test_trick_sentences_are_unique():
    assert len(TRICK_SENTENCES) == len(set(TRICK_SENTENCES))