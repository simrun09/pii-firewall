from pii_firewall.detector import by_start, detect


def hide(text, findings):
    mapping = {}       # placeholder → real value   (used to put things back)
    placeholders = {}  # real value  → placeholder  (so a repeated value gets the same one)
    counters = {}      # type → how many of that type so far

    # Pass 1, front to back: give each value its placeholder, in reading order
    for finding in findings:
        value = finding["text"]
        if value not in placeholders:
            kind = finding["type"]
            counters[kind] = counters.get(kind, 0) + 1
            placeholder = f"<{kind}_{counters[kind]}>"
            placeholders[value] = placeholder
            mapping[placeholder] = value

    # Pass 2, back to front: replace, so earlier positions never shift
    hidden = text
    for finding in sorted(findings, key=by_start, reverse=True):
        start, end = finding["start"], finding["end"]
        hidden = hidden[:start] + placeholders[finding["text"]] + hidden[end:]

    return hidden, mapping


def restore(text, mapping):
    for placeholder, value in mapping.items():
        text = text.replace(placeholder, value)
    return text


if __name__ == "__main__":
    message = "Call 9876543210 or mail help.desk@gmail.com. Again: 9876543210"
    hidden, mapping = hide(message, detect(message))
    print("Original: ", message)
    print("Hidden:   ", hidden)
    print("Mapping:  ", mapping)
    print("Restored: ", restore(hidden, mapping))