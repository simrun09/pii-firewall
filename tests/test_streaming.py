from pii_firewall.streaming import StreamRestorer

MAPPING = {"<PHONE_1>": "9876543210", "<EMAIL_1>": "a.b@gmail.com"}


def fake_restore(text):
    for placeholder, value in MAPPING.items():
        text = text.replace(placeholder, value)
    return text


def stream(chunks):
    restorer = StreamRestorer(fake_restore)
    output = ""
    for chunk in chunks:
        output += restorer.feed(chunk)
    output += restorer.flush()
    return output


REPLY = "Call <PHONE_1> or mail <EMAIL_1> now."
EXPECTED = "Call 9876543210 or mail a.b@gmail.com now."


def test_whole_reply_in_one_chunk():
    assert stream([REPLY]) == EXPECTED


def test_every_split_into_two_chunks():
    for i in range(len(REPLY) + 1):
        assert stream([REPLY[:i], REPLY[i:]]) == EXPECTED, i


def test_every_split_into_three_chunks():
    for i in range(len(REPLY) + 1):
        for j in range(i, len(REPLY) + 1):
            assert stream([REPLY[:i], REPLY[i:j], REPLY[j:]]) == EXPECTED, (i, j)


def test_one_character_at_a_time():
    assert stream(list(REPLY)) == EXPECTED


def test_a_real_less_than_sign_is_not_held():
    restorer = StreamRestorer(fake_restore)
    assert restorer.feed("if a < b then") == "if a < b then"


def test_a_lone_less_than_at_the_end_waits_for_the_next_chunk():
    restorer = StreamRestorer(fake_restore)
    assert restorer.feed("x <") == "x "
    assert restorer.feed(" y") == "< y"


def test_unfinished_placeholder_is_released_at_the_end():
    assert stream(["Call <PHO"]) == "Call <PHO"