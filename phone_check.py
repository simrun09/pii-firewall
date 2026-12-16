import re

def find_phone(text):
    match=re.search(r"[6-9]\d{9}", text)
    if match:
        return match.group()
    return None

print(find_phone("Call me at 9876543210 tomorrow"))
print(find_phone("No number here"))
print(find_phone("Call me at 98765 43210"))