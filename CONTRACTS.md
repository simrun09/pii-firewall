# Contracts

The agreed shapes that modules use to talk to each other. A module can change
its insides freely, as long as it keeps its contract.

## 1. Finding (output of the detector)

One piece of personal data found in a text.

```python
{"type": "PHONE", "start": 11, "end": 21, "text": "9876543210"}
```

- `type`: what kind of data. One of: PHONE, EMAIL, PAN, AADHAAR, CARD, UPI, PERSON
- `start`: position of the first character (counting from 0)
- `end`: position just after the last character, so `text[start:end]` gives the value
- `text`: the value itself

The detector takes a string and returns a list of findings (empty list if nothing found).

## 2. Test case (output of the fake data factory)

One test message plus the findings we expect the detector to find in it.
Stored one per line in a `.jsonl` file.

```json
{"text": "Call me at 9876543210 tomorrow", "expected": [{"type": "PHONE", "start": 11, "end": 21, "text": "9876543210"}]}
```

A test case with no personal data has `"expected": []`.

## 3. Coat-check (hide and restore)

- `hide(text, findings, session_id)` → the text with each finding replaced by a placeholder
- `restore(text, session_id)` → placeholders swapped back to the real values

```
hide("Call Priya at 9876543210", ..., "s1")  →  "Call <PERSON_1> at <PHONE_1>"
restore("Hi <PERSON_1>!", "s1")              →  "Hi Priya!"
```

Rules: the same value always gets the same placeholder within one session.
`restore(hide(text))` must give back exactly the original text.

## 4. Server (what apps send to the firewall)

The firewall accepts the same requests as OpenAI's chat API, so existing apps only
change the address they send to.

```
POST /v1/chat/completions
{"model": "...", "messages": [{"role": "user", "content": "Call Priya at 9876543210"}]}
```

It returns a response in the same shape OpenAI would.