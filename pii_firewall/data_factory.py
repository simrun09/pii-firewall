from faker import Faker
import random
import string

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


def make_pan():
    letters = string.ascii_uppercase
    series = "".join(random.choices(letters, k=3))
    surname_letter = random.choice(letters)
    number = "".join(random.choices("0123456789", k=4))
    check = random.choice(letters)
    return series + "P" + surname_letter + number + check


SENTENCES = {
    "PHONE": [
        ("Please call me at ", " after 6pm."),
        ("My number is ", ", WhatsApp works too."),
        ("For delivery updates contact ", " anytime."),
    ],
    "EMAIL": [
        ("Send the invoice to ", " by Friday."),
        ("My email is ", ", please reply there."),
        ("You can reach the team at ", " for support."),
    ],
    "PAN": [
        ("My PAN is ", " for the KYC form."),
        ("PAN number: ", ", please verify."),
        ("Please update PAN ", " in your records."),
    ],
}

MAKERS = {
    "PHONE": make_mobile,
    "EMAIL": fake.email,
    "PAN": make_pan,
}


def make_case(kind):
    before, after = random.choice(SENTENCES[kind])
    value = MAKERS[kind]()

    text = before + value + after
    start = len(before)
    end = start + len(value)

    return {
        "text": text,
        "expected": [{"type": kind, "start": start, "end": end, "text": value}],
    }


TRICK_SENTENCES = [
    "Your order 784930217465 has shipped.",
    "Tracking ID: 8812345678901234",
    "Apple launched a new phone today.",
    "The meeting is at 9:30 in room 204.",
    "Your bill total is Rs 98,765.43.",
    "Call the toll-free helpline 1800 123 4567.",
    "Flight AI 6789 departs at 10:45.",
    "PAN card applications open on Monday.",
    "Invoice INV-2024-00981 is attached.",
    "Please send the report to the main office.",
]


def make_trick_case():
    return {"text": random.choice(TRICK_SENTENCES), "expected": []}



if __name__ == "__main__":
    for kind in ["PHONE", "EMAIL", "PAN"]:
        print(make_case(kind))
    print(make_trick_case())