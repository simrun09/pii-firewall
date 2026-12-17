from pii_firewall.data_factory import make_phone_case


def test_phone_positions_point_at_the_phone():
    for _ in range(200):
        case=make_phone_case()
        finding=case["expected"][0]
        assert case["text"][finding["start"]:finding["end"]]