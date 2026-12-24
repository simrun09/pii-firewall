import sqlite3, threading
import time

from pii_firewall.detector import by_start, detect


def normalize(kind, value):
    if kind in ("PHONE", "AADHAAR", "CARD"):
        digits = ""
        for character in value:
            if character.isdigit():
                digits += character
        if kind == "PHONE":
            return digits[-10:]
        return digits
    if kind in ("EMAIL", "UPI"):
        return value.lower()
    if kind == "PAN":
        return value.upper()
    return value

class Vault:
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.lock = threading.Lock()
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS mappings (
                session_id  TEXT NOT NULL,
                placeholder TEXT NOT NULL,
                value       TEXT NOT NULL,
                kind        TEXT NOT NULL,
                key         TEXT NOT NULL,
                created_at  REAL NOT NULL,
                PRIMARY KEY (session_id, placeholder)
            )
        """)
        self.db.commit()

    def _placeholder_for(self, session_id, kind, value):
        key = normalize(kind, value)
        row = self.db.execute(
            "SELECT placeholder FROM mappings WHERE session_id = ? AND kind = ? AND key = ?",
            (session_id, kind, key),
        ).fetchone()
        if row:
            return row[0]

        (count,) = self.db.execute(
            "SELECT COUNT(*) FROM mappings WHERE session_id = ? AND kind = ?",
            (session_id, kind),
        ).fetchone()
        placeholder = f"<{kind}_{count + 1}>"
        self.db.execute(
            """
            INSERT INTO mappings (session_id, placeholder, value, kind, key, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (session_id, placeholder, value, kind, key, time.time()),
        )
        self.db.commit()
        return placeholder

    def hide(self, text, findings, session_id):
        # Pass 1, front to back: get or create each value's placeholder, in reading order
        placeholders = {}
        with self.lock:
            for finding in findings:
                placeholders[finding["text"]] = self._placeholder_for(
                    session_id, finding["type"], finding["text"]
                )

        # Pass 2, back to front: replace, so earlier positions never shift
        hidden = text
        for finding in sorted(findings, key=by_start, reverse=True):
            start, end = finding["start"], finding["end"]
            hidden = hidden[:start] + placeholders[finding["text"]] + hidden[end:]
        return hidden

    def restore(self, text, session_id):
        with self.lock:
            rows = self.db.execute(
                "SELECT placeholder, value FROM mappings WHERE session_id = ?",
                (session_id,),
            ).fetchall()
        for placeholder, value in rows:
            text = text.replace(placeholder, value)
        return text

    def forget_inactive(self, max_age_seconds, now=None):
        if now is None:
            now = time.time()
        with self.lock:
            self.db.execute(
                """
                DELETE FROM mappings WHERE session_id IN (
                    SELECT session_id FROM mappings
                    GROUP BY session_id
                    HAVING MAX(created_at) < ?
                )
                """,
                (now - max_age_seconds,),
            )
            self.db.commit()

    def forget_session(self, session_id):
        with self.lock:
            self.db.execute("DELETE FROM mappings WHERE session_id = ?", (session_id,))
            self.db.commit()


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