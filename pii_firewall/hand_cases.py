HAND_CASES = [
    # (message, [(type, exact text to hide), ...])

    # --- Phones: formats from my own contacts and messages ---
    ("Call me on (+91) 98123 45670 after lunch", [("PHONE", "(+91) 98123 45670")]),
    ("Contact: 91 87654 32109, ask for the manager", [("PHONE", "91 87654 32109")]),
    ("My number is 7012345689", [("PHONE", "7012345689")]),
    ("Bhaiya mera number 99887 76655 hai, call kar lena", [("PHONE", "99887 76655")]),
    ("New number: +91 6398765412", [("PHONE", "+91 6398765412")]),

    # --- Emails ---
    ("Send the photos to photos.share21@gmail.com", [("EMAIL", "photos.share21@gmail.com")]),
    ("Mera email dev.notes99@yahoo.co.in hai, wahan bhej do", [("EMAIL", "dev.notes99@yahoo.co.in")]),
    ("Reply on work mail: accounts.team@company.co.in", [("EMAIL", "accounts.team@company.co.in")]),
    ("forward it to studygroup2026@outlook.com pls", [("EMAIL", "studygroup2026@outlook.com")]),

    # --- PAN ---
    ("PAN:BKRPS4821L", [("PAN", "BKRPS4821L")]),
    ("My PAN is CQZPM7734H, please update KYC", [("PAN", "CQZPM7734H")]),
    ("Firm PAN AAAFR2231K for the GST form", [("PAN", "AAAFR2231K")]),
    ("PAN number DPXPK5590A aur Aadhaar dono chahiye", [("PAN", "DPXPK5590A")]),

    # --- Aadhaar (valid check digits, written the way I've seen them) ---
    ("Aadhaar 3396-9886-4580 for verification", [("AADHAAR", "3396-9886-4580")]),
    ("My Aadhaar is 9752 6184 8661", [("AADHAAR", "9752 6184 8661")]),
    ("aadhaar no. 533933767053, please link", [("AADHAAR", "533933767053")]),
    ("Aadhaar card number: 6487-5073-4358", [("AADHAAR", "6487-5073-4358")]),

    # --- Cards (valid check digits) ---
    ("Card 5848 8835 8595 8576 got declined", [("CARD", "5848 8835 8595 8576")]),
    ("Refund to 4956741881767995 please", [("CARD", "4956741881767995")]),
    ("Use card 5563-7548-4220-6542 for the booking", [("CARD", "5563-7548-4220-6542")]),
    ("Mere card ka number 5316 4744 6024 8474 hai", [("CARD", "5316 4744 6024 8474")]),

    # --- UPI ---
    ("GPay kar do 9812345670@okaxis pe", [("UPI", "9812345670@okaxis")]),
    ("Send to studyfund@ybl", [("UPI", "studyfund@ybl")]),
    ("My UPI ID: shop.counter2@okhdfcbank", [("UPI", "shop.counter2@okhdfcbank")]),
    ("Paytm: 7766554433@paytm", [("UPI", "7766554433@paytm")]),

    # --- Two details in one message ---
    ("Call 98712 34560 or mail help.desk21@gmail.com",
     [("PHONE", "98712 34560"), ("EMAIL", "help.desk21@gmail.com")]),
    ("PAN:EFGPH6612C, phone (+91) 90011 22334",
     [("PAN", "EFGPH6612C"), ("PHONE", "(+91) 90011 22334")]),
    ("UPI 9900112233@ybl, Aadhaar 3396 9886 4580",
     [("UPI", "9900112233@ybl"), ("AADHAAR", "3396 9886 4580")]),

    # --- Tricks: nothing personal in these ---
    ("Aadhaar XXXX XXXX 0123 verified", []),
    ("Your OTP is 482913, valid for 10 minutes", []),
    ("Order total Rs 1,24,999 paid via UPI", []),
    ("Call 100 for police or 108 for ambulance", []),
    ("Batch 2021-2025, roll no. 21CS1045", []),
    ("Mera PAN card abhi tak nahi aaya", []),
]


def to_case(text, items):
    expected = []
    for kind, value in items:
        start = text.find(value)
        if start == -1:
            raise ValueError(f"{value!r} not found in {text!r}")
        expected.append({
            "type": kind,
            "start": start,
            "end": start + len(value),
            "text": value,
        })
    return {"text": text, "expected": expected}


def hand_cases():
    cases = []
    for text, items in HAND_CASES:
        cases.append(to_case(text, items))
    return cases