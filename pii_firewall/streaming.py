import re

# Text ending with "<" followed only by placeholder characters, e.g. "<", "<PHO", "<PHONE_1"
PARTIAL_PLACEHOLDER = re.compile(r"<[A-Z0-9_]*$")


class StreamRestorer:
    def __init__(self, restore):
        self.restore = restore  # a function: text with placeholders → text with real values
        self.pending = ""       # characters held back because they might start a placeholder

    def feed(self, chunk):
        self.pending += chunk
        match = PARTIAL_PLACEHOLDER.search(self.pending)
        if match:
            ready = self.pending[:match.start()]
            self.pending = self.pending[match.start():]
        else:
            ready = self.pending
            self.pending = ""
        return self.restore(ready)

    def flush(self):
        ready = self.pending
        self.pending = ""
        return self.restore(ready)