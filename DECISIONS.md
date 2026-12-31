# Decisions

Every choice I make in this project, with the options I considered and why.

## D-001: Work inside WSL, not plain Windows
Date: 2026-12-16
Options considered: plain Windows (PowerShell), WSL (Ubuntu running inside Windows)
Chose: WSL
Why: Docker and GitHub's automatic checks run on Linux, and most guides online use
Linux commands. Using Linux from day one avoids "works on my laptop, fails on GitHub".
Trade-off: one more layer to understand, and project files must stay inside WSL
(~/projects), not on the C: drive, or things run slowly.
Would change if: WSL keeps causing problems. Plain Windows would still work for most modules.

## D-002: Make the GitHub repo public
Date: 2026-12-16
Options considered: public, private
Chose: public
Why: I want the project's history to show how it grew, session by session, with my own
decisions and mistakes. That honest trail is worth more than a polished final version.
Trade-off: early, unfinished code is visible to anyone.
Would change if: I ever need to add something that shouldn't be public (I'd keep that
out of the repo instead of making the whole repo private).


## D-003: Detect Indian mobile numbers only, for now
Date: 2026-12-16
Options considered: all Indian phone numbers (mobiles + landlines), mobiles only
Chose: mobiles only
Why: When I tried Faker's Indian phone numbers, they were a mix of mobiles, landlines and
odd formats. Landlines have area codes of different lengths and are written in many ways,
which makes the detector and the test data much harder. Mobiles are what people actually
type into chats and forms. Get mobiles right and measured first.
Formats covered: 9876543210, 98765 43210, +91 9876543210, +919876543210, 09876543210
Side effect: I don't use fake.phone_number() for test data. I wrote my own make_mobile()
that only makes mobiles in these 5 formats. Faker is still used for names and emails.
Would change if: the scorecard or real usage shows landlines matter.


## D-004: Handle overlapping findings with one rule: keep the longer one
Date: 2026-12-17
Problem: Some text gets two findings on the same characters. In a spaced card number,
12 of its 16 digits can look like a valid Aadhaar. In "rahul9876543210@gmail.com",
there's a PHONE inside the EMAIL. The coat-check (Module 4) can't replace the same
characters twice.
Options considered:
  A. Make the Aadhaar pattern stricter (fixes only the card case)
  B. One general rule in detect(): if two findings overlap, keep the longer one
Chose: B
Why: One rule in one place fixes every overlap, including ones I haven't found yet.
The longer match usually explains more of the text: a full card beats a piece of it,
a full email beats a number inside it.
Tie-break: if two overlapping findings are the same length, keep the one that starts first.
Would change if: the scorecard shows cases where the shorter finding was the right one.


## D-005: Detect UPI IDs by shape, not a list of known bank handles
Date: 2026-12-17
Options considered: a list of known handles (okaxis, ybl, paytm...), or the general shape
(handle @ letters, not followed by a dot and more letters)
Chose: the shape
Why: new banks and apps keep adding handles; a list would silently miss them.
Would change if: the scorecard shows false alarms from other "word@word" text.


## D-006: Fix gaps on one test set, confirm on a frozen fresh set
Date: 2026-12-20
Problem: after seeing exactly which hand-written cases failed, fixing the detector and
re-scoring on the same cases would be marking homework I'd already seen the answers to.
Options considered:
  A. Fix, then re-score on the same hand-written set
  B. Freeze a fresh set (same kinds of formats, new messages and values) BEFORE fixing,
     and use it as the honest exam
Chose: B
Why: it proves I fixed the kind of problem, not just those exact sentences.
Result: hand-written 83.9% → 100% recall; fresh set 38.5% → 100%.
Would change if: never, really. But the fresh set should be refreshed with messages
from people outside the project.


## D-007: Store the vault in SQLite
Date: 2026-12-20
Options considered: Python dictionary (forgets on restart), JSON file (slow to search,
must rewrite the whole file), SQLite (one file, built into Python), Redis (needs a server)
Chose: SQLite
Why: survives restarts, fast lookups, nothing to install. Tests can use an in-memory
SQLite database, so they stay fast and leave no files behind.
Would change if: we run several copies of the firewall at once (they'd need one shared
vault, so Redis).

## D-008: One placeholder per canonical value; restore uses the first spelling seen
Date: 2026-12-22
Problem: "9876543210" and "98765 43210" got different placeholders, so the AI thought
they were two different numbers.
Options considered:
  A. Keep comparing letter by letter (letter-perfect restore, but a confused AI)
  B. Compare a canonical form (digits only / lowercase / uppercase), restore to the
     first spelling seen in the conversation
Chose: B
Why: restore is only applied to the AI's reply, never to the user's own message (they
already have it). What matters is that each placeholder becomes a correct value, and
that the AI understands one person is one person.
Trade-off: a message containing two spellings of the same value won't round-trip
letter-perfectly. Rare, and harmless.
Would change if: users complain about the "first spelling" in replies.


## D-009: A fresh random session for every request, forgotten right after
Date: 2026-12-24
Discovery: the chat API is stateless. Every request contains the whole conversation
so far, so the firewall sees the full history each time.
Options considered:
  A. The app sends a conversation ID; the vault remembers mappings under it
  B. A new random session per request; hide the full history; delete the session after
Chose: B
Why: two users can never share a session (no cross-user leaks); numbering stays
consistent anyway because the same history is re-hidden in the same order; no real
values are kept after the request; apps don't need to change anything.
Trade-off: if an app drops very old messages from the history, numbering can shift.
But then the AI no longer sees those messages either, so it doesn't matter.
Would change if: an app sends only the latest message instead of the full history.

## D-010: The firewall holds the AI provider's API key
Date: 2026-12-24
Options considered: apps pass their own key through; the firewall holds the key
Chose: the firewall holds it (in .env, ignored by git)
Why: one key in one place; apps never see it, so they can't leak it; apps keep using
a dummy key, so they still only change one line (base_url).
Would change if: different apps need to be billed to different accounts.

## D-011: Use gemini-flash-lite-latest for the real-AI demo
Date: 2026-12-24
Options considered: gemini-3.8-flash (newest Flash), gemini-flash-lite-latest
Measured (same 3-word prompt, free tier, no retries):
  gemini-3.8-flash: 46 s, then 4 min, then timed out at 90 s
  gemini-flash-lite-latest: 2.5 s
Chose: gemini-flash-lite-latest
Why: fast and reliable on the free tier; the demo only needs short, simple replies.
Would change if: the full Flash model becomes reliably fast, or replies need more quality.
Note: it's only a setting in .env (UPSTREAM_MODEL), so changing it needs no code change.