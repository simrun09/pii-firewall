import re
from pii_firewall.checksums import is_valid_verhoeff
from pii_firewall.checksums import is_valid_luhn, is_valid_verhoeff

PHONE_PATTERN = re.compile(
    r"""
    (?<!\d)                           # no digit right before: don't start inside a longer number
    (?:\(\+91\)\ ?|\+91\ ?|91\ |0)?   # optional prefix: (+91), +91, "91 " or a leading 0
    [6-9]\d{4}                        # first 5 digits: Indian mobiles start with 6-9
    \ ?                               # optional space in the middle (98765 43210)
    \d{5}                             # last 5 digits
    (?!\d)                            # no digit right after: don't stop inside a longer number
    """,
    re.VERBOSE,
)


EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

PAN_PATTERN = re.compile(r"\b[A-Z]{3}[ABCFGHJLPT][A-Z]\d{4}[A-Z]\b")

AADHAAR_PATTERN = re.compile(
    r"""
    (?<![\d+])       # no digit or + right before (+91 numbers are phones, not Aadhaar)
    [2-9]\d{3}       # first 4 digits: Aadhaar never starts with 0 or 1
    [\ -]?\d{4}         # optional space, next 4 digits
    [\ -]?\d{4}         # optional space, last 4 digits
    (?!\d)           # no digit right after
    """,
    re.VERBOSE,
)

CARD_PATTERN = re.compile(
    r"""
    (?<!\d)              # no digit right before
    \d{4}                # first group of 4 digits
    (?:[\ -]?\d{4}){3}   # 3 more groups, each maybe after a space or a hyphen
    (?!\d)               # no digit right after
    """,
    re.VERBOSE,
)

UPI_PATTERN = re.compile(
    r"""
    (?<![A-Za-z0-9._-])   # don't start in the middle of a word
    [A-Za-z0-9._-]{2,}    # the handle: a name, a number, or both (rahul.s, 9876543210)
    @
    [A-Za-z]{2,}          # the bank or app part: okaxis, ybl, paytm (letters only)
    (?![A-Za-z0-9])       # the bank part ends here...
    (?!\.[A-Za-z])        # ...and is not followed by .com/.in (that would be an email)
    """,
    re.VERBOSE,
)

PATTERNS = {
    "PHONE": PHONE_PATTERN,
    "EMAIL": EMAIL_PATTERN,
    "PAN": PAN_PATTERN,
    "AADHAAR": AADHAAR_PATTERN,
    "CARD": CARD_PATTERN,
    "UPI": UPI_PATTERN,
}

def is_valid_aadhaar(text):
    return is_valid_verhoeff(text.replace(" ", "").replace("-", ""))

def is_valid_card(text):
    return is_valid_luhn(text.replace(" ", "").replace("-", ""))

VALIDATORS = {
    "AADHAAR": is_valid_aadhaar,
    "CARD": is_valid_card,
}

def by_start(finding):
    return finding["start"]

def length(finding):
    return finding["end"] - finding["start"]


def longest_first(finding):
    return (-length(finding), finding["start"])


def overlaps(a, b):
    return a["start"] < b["end"] and b["start"] < a["end"]


def remove_overlaps(findings):
    kept = []
    for finding in sorted(findings, key=longest_first):
        clashes = False
        for other in kept:
            if overlaps(finding, other):
                clashes = True
        if not clashes:
            kept.append(finding)
    kept.sort(key=by_start)
    return kept

def detect(text):
    findings = []
    for kind, pattern in PATTERNS.items():
        for match in pattern.finditer(text):
            validator = VALIDATORS.get(kind)
            if validator and not validator(match.group()):
                continue
            findings.append({
                "type": kind,
                "start": match.start(),
                "end": match.end(),
                "text": match.group(),
            })
    return remove_overlaps(findings)
