from pii_firewall.detector import by_start, detect


class Vault:
    def __init__(self):
        self.sessions = {}  # session_id → that conversation's ledgers

    def _ledgers(self, session_id):
        return self.sessions.setdefault(
            session_id,
            {"placeholders": {}, "mapping": {}, "counters": {}},
        )

    def hide(self, text, findings, session_id):
        ledgers = self._ledgers(session_id)
        placeholders = ledgers["placeholders"]  # real value  → placeholder
        mapping = ledgers["mapping"]            # placeholder → real value
        counters = ledgers["counters"]          # type → how many so far

        # Pass 1, front to back: give each new value its placeholder, in reading order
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
        return hidden

    def restore(self, text, session_id):
        for placeholder, value in self._ledgers(session_id)["mapping"].items():
            text = text.replace(placeholder, value)
        return text


if __name__ == "__main__":
    vault = Vault()
    conversation = [
        "Remind 9876543210 about the EMI",
        "Also call 8765432109",
        "Did you remind 9876543210?",
    ]
    for message in conversation:
        print(message, "  →  ", vault.hide(message, detect(message), "chat-A"))

    ai_reply = "Sure, I'll call <PHONE_2> and remind <PHONE_1> tomorrow."
    print("\nAI replied:   ", ai_reply)
    print("User sees:    ", vault.restore(ai_reply, "chat-A"))