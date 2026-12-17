from faker import Faker
from pii_firewall.checksums import verhoeff_check_digit, luhn_check_digit
import random
import string
import json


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


def make_aadhaar():
    first = random.choice("23456789")
    middle = "".join(random.choices("0123456789", k=10))
    digits = first + middle + verhoeff_check_digit(first + middle)

    formats = [
        digits,                                              # 234567890123
        digits[:4] + " " + digits[4:8] + " " + digits[8:],   # 2345 6789 0123
    ]
    return random.choice(formats)

def make_card():
    first = random.choice("45")
    middle = "".join(random.choices("0123456789", k=14))
    digits = first + middle + luhn_check_digit(first + middle)

    groups = [digits[0:4], digits[4:8], digits[8:12], digits[12:16]]
    formats = [
        digits,               # 4111111111111111
        " ".join(groups),     # 4111 1111 1111 1111
        "-".join(groups),     # 4111-1111-1111-1111
    ]
    return random.choice(formats)

UPI_HANDLES = ["okaxis", "okhdfcbank", "oksbi", "okicici", "ybl", "ibl", "paytm", "apl"]


def make_upi():
    number = random.choice("6789") + "".join(random.choices("0123456789", k=9))
    name = random.choice([fake.user_name(), number])
    return name + "@" + random.choice(UPI_HANDLES)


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
        "AADHAAR": [
        ("My Aadhaar number is ", " for verification."),
        ("Aadhaar: ", ", please link it to my account."),
        ("Please update Aadhaar ", " in the records."),
    ],
        "CARD": [
        ("Charge my card ", " for the order."),
        ("Card number: ", ", expiry next year."),
        ("Please refund to card ", " by Monday."),
    ],
        "UPI": [
        ("Send the money to ", " on GPay."),
        ("My UPI ID is ", ", please pay there."),
        ("Pay ", " for the dinner bill."),
    ],
}


MAKERS = {
    "PHONE": make_mobile,
    "EMAIL": fake.email,
    "PAN": make_pan,
    "AADHAAR": make_aadhaar,
    "CARD": make_card,
    "UPI": make_upi,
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
    "Train 12627 Karnataka Express, PNR status confirmed.",
    "IFSC code for the branch is SBIN0001234.",
    "India won by 7 wickets, chasing 245 in 46.3 overs."
    "Pincode 560034, Koramangala, Bengaluru.",
    "Server IP 192.168.1.45 is down since 10:15.",
    "Model number SM-A546E is out of stock.",
    "Your OTP will expire in 5 minutes, do not share it.",
    "Contact support through the help section of the app.",
    "Sensex closed at 81,765.32, up 1.2%.",
    "Booking reference 9845XQ27 confirmed for 18-12-2026."
    "My PNR is 1234567890, please check the status.",
    "The parcel with tracking number 1Z999AA10123456784 is delayed."
]


def make_trick_case():
    return {"text": random.choice(TRICK_SENTENCES), "expected": []}


def build_cases(seed=42):
    random.seed(seed)
    Faker.seed(seed)

    cases = []
    for kind in ["PHONE", "EMAIL", "PAN", "AADHAAR", "CARD", "UPI"]:
        for _ in range(30):
            cases.append(make_case(kind))
    for sentence in TRICK_SENTENCES:
        cases.append({"text": sentence, "expected": []})

    random.shuffle(cases)
    return cases


def save_cases(cases, path):
    with open(path, "w") as f:
        for case in cases:
            f.write(json.dumps(case) + "\n")


if __name__ == "__main__":
    cases = build_cases()
    save_cases(cases, "data/test_cases.jsonl")
    print(f"Saved {len(cases)} test cases to data/test_cases.jsonl")