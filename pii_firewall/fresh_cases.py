from pii_firewall.hand_cases import to_case

FRESH_CASES = [
    ("Office landline? No, mobile: (+91) 97654 31208", [("PHONE", "(+91) 97654 31208")]),
    ("Reach me at (+91)88990 12345 anytime", [("PHONE", "(+91)88990 12345")]),
    ("Driver ka number 91 70123 45698 hai", [("PHONE", "91 70123 45698")]),
    ("Contact 91 93456 78012 for delivery", [("PHONE", "91 93456 78012")]),
    ("Please call 8899001122 tomorrow", [("PHONE", "8899001122")]),
    ("Aadhaar 5495-8504-6563 attached", [("AADHAAR", "5495-8504-6563")]),
    ("aadhaar: 3968-1790-6350, please verify", [("AADHAAR", "3968-1790-6350")]),
    ("Aadhaar no 3683 1848 3154", [("AADHAAR", "3683 1848 3154")]),
    ("PAN:GHKPL3390Q for ITR", [("PAN", "GHKPL3390Q")]),
    ("Mail rk.accounts@gmail.com ya call (+91) 90909 12121",
     [("EMAIL", "rk.accounts@gmail.com"), ("PHONE", "(+91) 90909 12121")]),
    ("Card 5758-9399-1809-5227 and Aadhaar 6860-4026-3389 dono bhej diye",
     [("CARD", "5758-9399-1809-5227"), ("AADHAAR", "6860-4026-3389")]),
    ("Masked Aadhaar XXXX XXXX 6350 download ho gaya", []),
    ("Mera number abhi change hua hai, kal bataunga", []),
]


def fresh_cases():
    cases = []
    for text, items in FRESH_CASES:
        cases.append(to_case(text, items))
    return cases