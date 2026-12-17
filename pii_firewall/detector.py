import re

PHONE_PATTERN = re.compile(r"[6-9]\d{9}")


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
