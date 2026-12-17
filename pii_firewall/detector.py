import re

PHONE_PATTERN = re.compile(
    r"""
    (?<!\d)          # no digit right before: don't start inside a longer number
    (?:\+91\ ?|0)?   # optional prefix: +91 (maybe with a space) or a leading 0
    [6-9]\d{4}       # first 5 digits: Indian mobiles start with 6-9
    \ ?              # optional space in the middle (98765 43210)
    \d{5}            # last 5 digits
    (?!\d)           # no digit right after: don't stop inside a longer number
    """,
    re.VERBOSE,
)


def find_phones(text):
    findings = []
    for match in PHONE_PATTERN.finditer(text):
        findings.append({
            "type": "PHONE",
            "start": match.start(),
            "end": match.end(),
            "text": match.group(),
        })
    return findings
