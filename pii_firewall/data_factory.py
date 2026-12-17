from faker import Faker
import random

fake = Faker("en_IN")


def make_mobile():
    first=random.choice("6789")
    rest="".join(random.choices("0123456789", k=9))
    number=first+rest
    formats=[
        number,
        number[:5]+" "+number[5:],
        "+91"+number,
        "+91 "+number,
        "0"+number]
    return random.choice(formats)


SENTENCES = [
    ("Please call me at ", " after 6pm."),
    ("My number is ", ", WhatsApp works too."),
    ("For delivery updates contact ", " anytime."),
]


def make_phone_case():
    before, after = random.choice(SENTENCES)
    phone = make_mobile()

    text = before + phone + after
    start = len(before)
    end = start + len(phone)

    return {
        "text": text,
        "expected": [{"type": "PHONE", "start": start, "end": end, "text": phone}],
    }


if __name__ == "__main__":
    for _ in range(5):
        print(make_phone_case())