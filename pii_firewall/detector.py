import re

def find_phone(text):
    match=re.search(r"[6-9]\d{9}", text)
    if match:
        return match.group()
    return None
