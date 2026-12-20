# PII Firewall

A small program that finds personal details (Indian phone numbers, emails, PAN,
Aadhaar, card numbers, UPI IDs) in text, so they can be hidden before the text is
sent to an AI service like ChatGPT.

Status: work in progress. The detector is done and measured (Milestone 1).
Next: replacing the details with placeholders and putting them back afterwards.

## What it detects

| Type | Example (fake) | How |
|---|---|---|
| Phone | +91 98765 43210, (+91) 98765 43210, 98765-style formats | pattern |
| Email | name@example.com | pattern |
| PAN | ABCPK1234D | pattern (real holder-type letters) |
| Aadhaar | 2345 6789 0123, 2345-6789-0123 | pattern + Verhoeff check digit |
| Card | 4111 1111 1111 1111 | pattern + Luhn check digit |
| UPI | name@okaxis | pattern (shape, not a list of banks) |

When two findings overlap (e.g. a phone number inside an email), the longer one wins.

## How I measured it

Three test sets, because a single set built by the same person who built the
detector only proves the detector handles what that person already thought of.

| Test set | What it is | Recall | Precision |
|---|---|---|---|
| Factory | 200 generated messages, incl. 20 trick messages with no personal data | 100% | 100% |
| Hand-written | 34 messages in formats I've actually seen (brackets, hyphens, Hinglish) | 100% | 100% |
| Fresh | 13 messages frozen before the last fixes, never tuned against | 100% | 100% |

The hand-written set first scored 83.9% recall. It caught formats my generated data
never had: (+91) 98765 43210, 91 98765 43210, and Aadhaar numbers with hyphens.
I fixed the kind of problem, not the specific cases, and confirmed it on the fresh set
(38.5% recall before the fix, 100% after).

**Known limitations**
- The fresh set was still written with knowledge of the fix. A truly independent test
  needs messages from people who haven't seen this project.
- Landline numbers aren't detected yet (decision D-003).
- Names and addresses aren't detected yet (planned, using a small AI model).

## Run it

    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    python -m pytest
    python -m pii_firewall.scorecard

## How this project was built

Every decision, with the options I considered, is in DECISIONS.md.
The session-by-session log, including what went wrong, is in LOG.md.