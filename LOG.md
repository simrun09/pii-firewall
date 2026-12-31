# Project log

## Session 1 - 2026-12-16

Goal: set up the project and run my first piece of project code.

### Steps to run phone_check.py

1. Opened the Ubuntu (WSL) terminal from the Windows Start menu.
2. Checked my tools are installed:
   - `python3 --version` → Python 3.12.3
   - `git --version` → git 2.43.0
   - `code --version` → VS Code 1.146.0
3. Created the project folder inside WSL (not on C:, because C: is slow from WSL):
   - `mkdir -p ~/projects/pii-firewall`
   - `cd ~/projects/pii-firewall`
   - `pwd` to confirm where I am
4. Checked git knows my name and email: `git config --global user.name` / `user.email` (already set).
5. Created the virtual environment (this project's private toolbox):
   - `python3 -m venv .venv`
6. Activated it: `source .venv/bin/activate` → prompt now starts with `(.venv)`.
7. Confirmed Python comes from the toolbox: `which python` → path ends in `pii-firewall/.venv/bin/python`.
8. Opened the project in VS Code from the terminal: `code .` (VS Code runs inside WSL; bottom-left shows "WSL: Ubuntu").
9. Created `phone_check.py` with a `find_phone()` function that uses the pattern `[6-9]\d{9}`
   (one digit 6-9, then 9 more digits = an Indian mobile number).
10. Ran it in VS Code's terminal (with `(.venv)` active): `python phone_check.py`
    - "Call me at 9876543210 tomorrow" → `9876543210`
    - "No number here" → `None`
    - "Call me at 98765 43210" → `None` (the space breaks the pattern!)
11. Created `.gitignore` with `.venv/` so the toolbox isn't saved in git.
12. First commit: `git init -b main`, `git add .`, `git commit -m "..."`.

### Every time I start a new session
    cd ~/projects/pii-firewall
    source .venv/bin/activate

### Learned
venv gives this project its own separate set of libraries, so installing or upgrading something here never breaks other projects on my system (and vice versa).

### Confused about
(anything unclear, even slightly)

### Next
- Make the phone finder handle numbers written with spaces, like 98765 43210.
- Put the project on GitHub (start of Session 2).


## Session 2 - 2026-12-16

Goal: put the project on GitHub.

### Steps
1. Started the session: `cd ~/projects/pii-firewall` and `source .venv/bin/activate`.
2. Installed GitHub's terminal tool: `sudo apt install gh`.
3. Logged in: `gh auth login` → already logged in as simrun09.
4. Created the repo and uploaded my commits in one go:
   `gh repo create pii-firewall --public --source=. --push`
5. Opened it in the browser to check: `gh repo view --web`.
6. Wrote DECISIONS.md with my first two decisions (WSL, public repo).

### Learned
- git is the save history on my computer; GitHub is an online copy of that history.
- `origin` is the nickname for my GitHub copy.
- The everyday loop: `git add .` (pack the box) → `git commit -m "..."` (seal and label it,
  saved locally) → `git push` (send it to GitHub).

### Confused about
Nothing for now.

### Next
- Session 3: set up the project's folder structure and write my first automated test.
- Still pending from Session 1: make the phone finder handle numbers with spaces (Module 2).



## Session 3 - 2026-12-16

Goal: organize the code properly and write my first automated tests.

### Steps
1. Started the session: `cd ~/projects/pii-firewall` and `source .venv/bin/activate`.
2. Installed pytest into the project's toolbox: `pip install pytest`.
3. Created the folder structure:
   - `pii_firewall/` for the code, with an empty `__init__.py` (marks it as a package)
   - `tests/` for the tests
4. Moved my phone finder: `git mv phone_check.py pii_firewall/detector.py`, and removed
   the print lines (checking is now the tests' job).
5. Wrote 3 tests in `tests/test_detector.py`:
   - finds a plain 10-digit number → passes
   - returns None when there's no number → passes
   - finds a number with a space ("98765 43210") → fails (known bug)
6. Ran them: `python -m pytest -v` → 2 passed, 1 failed. Read the error:
   `assert None == '98765 43210'` = expected the number, got None.
7. Marked the known bug with `@pytest.mark.xfail` so it doesn't hide new failures.
   Result: 2 passed, 1 xfailed.
8. Committed and pushed to GitHub.

### Learned
- A test is code that checks my code automatically, so I can change things without
  fear of silently breaking what already worked.
- `assert` means "this must be true"; pytest runs every function named `test_...`.
- xfail = "I know this fails, it's on my to-do list." When it starts passing, I'll know the bug is fixed.

### Confused about
Nothing for now.

### Next
- Session 4 (last of Module 0): write down the project's four contracts, and save the
  list of installed libraries so the project can be rebuilt anywhere.


  ## Session 4 - 2026-12-16

Goal: write down how the project's parts will talk to each other. Last session of Module 0.

### Steps
1. Warm-up: activated the toolbox and ran `python -m pytest -v` → 2 passed, 1 xfailed.
2. Explored text positions in Python's interactive mode (`python`, then `exit()` to leave):
   - `text = "Call me at 9876543210 tomorrow"`
   - `text[11:21]` → `'9876543210'` (counting starts at 0; the end position is not included)
3. Wrote CONTRACTS.md with the 4 agreed shapes:
   - Finding: type, start, end, text
   - Test case: a message + the findings expected in it (one per line in a .jsonl file)
   - Coat-check: hide() and restore()
   - Server: accepts the same requests as OpenAI's chat API
4. Saved the toolbox's shopping list: `pip freeze > requirements.txt`
   (anyone can rebuild it with `pip install -r requirements.txt`).
5. Committed and pushed to GitHub.

### Learned
- A contract is the agreed shape of data between two parts of the project. As long as
  the shape stays the same, each part can change on the inside without breaking the others.
- Positions (start/end) say exactly where a finding is, so the right characters get replaced
  even if the same value appears twice.
- `.venv` stays out of git; requirements.txt goes in, because it can rebuild `.venv` anywhere.

### Confused about
Nothing for now.

### Noticed
My current find_phone() returns just the number, not a full finding (type, start, end, text).
It doesn't follow contract 1 yet. Fixing that is the first job in Module 2.

### Next
- Module 1, Session 5: start the fake data factory (generate test messages with fake
  Indian names, phones and PANs, where we know exactly where each one is).



  ## Session 5 - 2026-12-16 / 17

Goal: start the fake data factory (Module 1).

### Steps
1. Installed Faker: `pip install faker`.
2. Explored it in interactive mode with `Faker("en_IN")`: names, emails, phone numbers.
3. Noticed Faker's phone numbers come in many formats, some not even mobiles
   (e.g. 3813112043, 06805287937, +910138174066).
4. Tried my detector on `+919922043755` → it returned `9199220437`, a WRONG number.
   It grabbed the 9 from +91. Added this as an xfail test.
5. Decided to detect mobiles only (D-003) and parked landlines.
6. Wrote `pii_firewall/data_factory.py`:
   - `make_mobile()`: a random mobile in one of 5 real-world formats
   - `make_phone_case()`: plants that mobile into a sentence and records exactly where
     it is (start = length of the text before it), in the contract 2 shape
7. Ran it directly: `python -m pii_firewall.data_factory` → 5 printed test cases.
8. Wrote a test that makes 200 cases and checks `text[start:end]` is the planted phone.
9. pytest: 3 passed, 2 xfailed.
10. Updated requirements.txt with `pip freeze > requirements.txt`, committed and pushed.

### Learned
- Fake data lets me test a privacy tool without using anyone's real details.
- If I build the sentence myself, I know exactly where the personal data is: like hiding
  Easter eggs myself, so I know where every egg is.
- Test sentences must not contain extra personal data (like a name) that isn't marked
  as expected, or the scorecard would be wrong later.
- Don't trust a tool blindly: Faker's "Indian phones" weren't all mobiles.
- When I find a bug, the first step is writing a test that shows it.

### Confused about
Nothing for now.

### Next
- Session 6: make test cases for more types (email, PAN), and messages with NO personal
  data in them (to catch false alarms).




## Session 6 - 2026-12-17

Goal: more kinds of personal data in the factory, plus trick messages with none.

### Steps
1. Learned how a PAN is built: 3 series letters + holder type (P = person) + surname
   letter + 4 digits + check letter. Wrote `make_pan()` to follow that shape.
2. Replaced `make_phone_case()` with one `make_case(kind)` that works for PHONE, EMAIL
   and PAN, using two lookup tables (dictionaries): SENTENCES and MAKERS.
3. The old test broke immediately (it imported a function that no longer existed).
   That's the test doing its job. Rewrote it with `@pytest.mark.parametrize` so one
   test runs for all 3 types, 200 cases each.
4. Added TRICK_SENTENCES: messages with no personal data that look risky
   (long order IDs, amounts, flight numbers, "Apple", "PAN card"). `make_trick_case()`
   returns them with `"expected": []`.
5. Tried my detector on an order ID → it found `7893021746` inside it: a false alarm.
   Added it as an xfail test.
6. pytest: 6 passed, 3 xfailed. Committed and pushed.

### Learned
- A dictionary is a lookup table: give it a key, get a value. It can even hold functions
  (MAKERS stores the functions; the `()` is what actually calls one).
- One general function beats three copies: a fix happens in one place, and adding a new
  type means adding data, not code.
- Tests make changing code safe: renaming a function broke a test right away, so nothing
  stayed silently broken.
- False alarms matter as much as misses: a detector that hides every number makes the
  AI useless. Trick messages measure this.

### Confused about
Nothing for now.

### Known detector bugs so far (all have xfail tests)
1. Misses numbers with spaces (98765 43210)
2. +91 numbers return a wrong number (grabs the 9 from 91)
3. Finds "phones" inside longer ID numbers

### Next
- Session 7 (last of Module 1): generate the full test file: 200 cases mixing all types
  and trick messages, saved as a .jsonl file.



## Session 7 - 2026-12-17

Goal: generate the full test dataset (last session of Module 1).

### Steps
1. Added trick sentences (train/PNR, IFSC, cricket score, pincode, IP address, model
   number, OTP, Sensex, booking reference...). 20 in total.
2. Wrote `build_cases(seed=42)`: 60 PHONE + 60 EMAIL + 60 PAN + each trick sentence once,
   shuffled. Seeded both `random` and `Faker` so the output is always identical.
3. Wrote `save_cases()`: writes one JSON test case per line to `data/test_cases.jsonl`.
4. `python -m pii_firewall.data_factory` → saved the dataset.
5. Regenerated it and ran `git status` → "nothing to commit": proof the seed works.
6. Added tests: same seed gives same cases, dataset has 200 cases, no duplicate tricks.
7. The 200-cases test FAILED at first (190, then 193): I hadn't added all the trick
   sentences yet. The test caught it immediately.
8. pytest: 9 passed, 3 xfailed. Committed and pushed.

### Learned
- A seed makes "random" repeatable: same seed → same output, like shuffling cards with
  a fixed recipe. Scores can only be compared if the test set is identical every time.
- Changing the ingredients (adding sentences) changes the output even with the same seed.
  That change is intended, so it gets committed.
- Each trick sentence is used once: repeating one would count the same false alarm
  several times and unfairly lower the score.
- JSON Lines (.jsonl) = one JSON record per line.
- Reading a test failure: "assert 190 == 200" means expected 200, got 190.

### Confused about
Nothing for now.

### Next
- Module 2, Session 8: start the real pattern detector. First job: make find_phone
  return proper findings (type, start, end, text), following contract 1.



## Session 8 - 2026-12-17

Goal: make the detector follow contract 1 (Module 2 begins).

### Steps
1. Rewrote the detector as `find_phones(text)`:
   - `re.compile` stores the pattern once, in PHONE_PATTERN
   - `finditer` loops over EVERY match (re.search only found the first)
   - each match becomes a finding: type, start (`match.start()`), end (`match.end()`), text
   - returns a list: one item per phone, `[]` if none
2. Tried it: "Call 9876543210 or 8765432109" → two findings, at positions 5-15 and 19-29.
3. Rewrote the tests to check whole findings (positions included), added a test for two
   numbers in one message, and rewrote the 3 known bugs with the exact correct answers.
4. pytest: 10 passed, 3 xfailed. Committed and pushed.

### Learned
- `re.search` stops at the first match; `re.finditer` gives all of them with positions.
- Returning a list every time (even empty) is simpler than sometimes a value, sometimes None.
- Tests should check the exact positions, not just the text, because the coat-check
  will replace characters by position later.

### Confused about
Nothing for now.

### Next
- Session 9: fix the three known bugs by improving the phone pattern, one at a time,
  and watch each xfail flip.


## Session 9 - 2026-12-17

Goal: fix the three known phone bugs.

### Steps
1. Fix 1, boundaries: added `(?<!\d)` before and `(?!\d)` after the pattern
   ("no digit right before / right after"). The order ID test XPASSed → removed its xfail.
   Side effect: +91 numbers went from "wrong number" to "not found at all".
2. Fix 2, the space: split the 10 digits into `[6-9]\d{4} ?\d{5}`.
   The `?` makes the space optional. The spaces test XPASSed.
3. Fix 3, prefixes: added `(?:\+91 ?|0)?` at the front (optional "+91" or "0").
   The country code test XPASSed. Removed the last xfail lines.
4. Rewrote the pattern in verbose mode (re.VERBOSE) with a comment on every line.
   In verbose mode, plain spaces are ignored, so a real space is written as `\ `.
5. pytest: 13 passed, all known bugs fixed. Committed and pushed.

### Learned
- Regex is built from small blocks: `\d`, `[6-9]`, `{n}`, `?` (optional),
  `(?:A|B)` (A or B), lookarounds `(?<!\d)` / `(?!\d)` (check a neighbour without
  including it).
- Fix one bug at a time and run the tests after each, so I know which change did what.
- XPASS = a test I expected to fail now passes → the bug is fixed → remove the xfail
  marker so the test guards against it from now on.
- A readable pattern with comments is worth it: tests proved the rewrite behaves the same.

### Confused about
Nothing for now.

### Next
- Session 10: detectors for email and PAN (each with its own pattern and tests).


## Session 10 - 2026-12-17

Goal: detect emails and PANs, with one function for all types.

### Steps
1. Wrote PAN_PATTERN: 3 letters + holder type [ABCFGHJLPT] + letter + 4 digits + letter,
   with \b (word boundary) on both sides so it isn't found inside longer codes.
   Real holder types (C company, F firm...) included, not just P from my fake data.
2. Wrote EMAIL_PATTERN: name part + @ + domain + . + ending of 2+ letters.
   Deliberately simple: covers what people actually type.
3. Replaced find_phones() with detect(text): one PATTERNS table (type → pattern), one loop
   over it, then findings sorted by start so they're in the same order as the text.
4. Renamed find_phones → detect in the tests (VS Code: Ctrl+H, find and replace).
5. Added 7 tests: emails, email at the end of a sentence, person and company PANs,
   PAN inside a longer code, the word "PAN" alone, findings in text order.
6. pytest: 20 passed. Committed and pushed.

### Learned
- Same trick as the factory: one lookup table + one loop beats a function per type.
- \b = word boundary (edge of a word). Works for PAN because it's all letters/digits.
- Backtracking: a greedy pattern grabs too much, then steps back until the rest fits.
  That's why "help.desk@example.in." doesn't include the full stop.
- Sorting with a key: `findings.sort(key=by_start)` sorts by each finding's start.

### Noticed
An email containing a phone number ("rahul9876543210@gmail.com") gives two overlapping
findings. Parked for Module 4.

### Confused about
Nothing for now.

### Next
- Session 11: Aadhaar numbers, and the Verhoeff checksum that separates real-looking
  Aadhaar numbers from random 12-digit numbers.


## Session 11 - 2026-12-17

Goal: detect Aadhaar numbers, using their built-in check digit to avoid false alarms.

### Steps
1. Learned about check digits: Aadhaar's last digit is calculated from the first 11
   with the Verhoeff formula. It catches every single-digit typo and swapped neighbours.
2. Wrote `pii_firewall/checksums.py`: the published Verhoeff tables, `is_valid_verhoeff()`
   and `verhoeff_check_digit()`. Tested against the published example (236 → check digit 3).
   5 tests, all passed first time.
3. Added AADHAAR_PATTERN (12 digits, first digit 2-9, optional spaces in groups of 4,
   not right after a digit or a +). Without the checksum, my order-ID trick test went RED:
   784930217465 was reported as an Aadhaar. The trick messages caught the false alarm.
4. Added VALIDATORS: for AADHAAR, a match only counts if the check digit is valid.
5. Bug: the checksum didn't seem to run (2 tests still red). Cause: ____________
   Debugged by checking the validator alone first (is_valid_aadhaar), then the loop.
6. Added make_aadhaar() to the factory (valid fake numbers, with or without spaces)
   and 3 detector tests: 100 valid numbers found, wrong check digit rejected,
   a +91 phone whose digits also pass the Aadhaar check is still only a PHONE.
7. pytest: 29 passed. Committed and pushed.

### Learned
- A check digit lets a number verify itself, so a shape alone isn't enough to call
  something an Aadhaar. A random 12-digit number passes by accident only ~1 in 10 times.
- `%` is the remainder ("wraps around", like a clock). `enumerate` gives position + item.
- `dict.get(key)` returns None instead of crashing when the key is missing.
- `continue` skips the rest of this loop round and goes to the next item.
- Debugging = narrowing down: test the smallest piece alone first, then the code around it.

### Confused about
Nothing for now.

### Next
- Session 12 (last of Module 2): credit/debit card numbers with the Luhn check digit,
  UPI IDs, and rebuilding the dataset to include the new types.


## Session 12 - 2026-12-17

Goal: detect card numbers using the Luhn check digit.

### Steps
1. Learned Luhn: from the right, double every second digit, subtract 9 if over 9,
   add everything up; valid if the total ends in 0. Did the textbook example by hand
   (79927398713 → total 70 → valid).
2. Wrote `is_valid_luhn()` and `luhn_check_digit()` (tries all 10 digits; simple and
   obviously correct). Tested with the textbook example and the published test card
   4111 1111 1111 1111. Never using real card numbers.
3. Added CARD_PATTERN: 4 groups of 4 digits, optionally separated by spaces or hyphens.
   Added is_valid_card() to VALIDATORS. `detect()` itself didn't change at all.
4. Added make_card() to the factory (starts with 4 or 5, valid Luhn digit, 3 formats).
5. A test with 200 generated cards FAILED: in spaced cards, 12 of the 16 digits sometimes
   look like an Aadhaar AND pass the Verhoeff check by chance (~1 in 10). One card gave
   two overlapping findings: CARD and a fake AADHAAR inside it.
6. Marked it xfail. pytest: 35 passed, 1 xfailed. Committed and pushed.

### Learned
- Luhn is simpler than Verhoeff (no tables) but misses some swapped neighbours.
- `" ".join(groups)` is the reverse of slicing: joins pieces with a separator.
- `assert x, something` prints `something` when it fails, which is very useful for debugging.
- Testing 200 random examples finds rare bugs that 1-2 hand-made examples never would.
- Plans change: Module 2 grows to 6 sessions to handle overlaps properly.

### Confused about
Nothing for now.

### Decision to make in Session 13 (D-004)
How to handle overlapping findings: a stricter Aadhaar pattern (fixes this case only),
or one general rule "if two findings overlap, keep the longer one" (fixes all overlaps,
including the email-with-phone case from Session 10).

### Next
- Session 13 (last of Module 2): decide D-004 and fix overlaps, add UPI IDs, rebuild
  the dataset with all types.


## Session 13 - 2026-12-17

Goal: fix overlapping findings (D-004), add UPI IDs, rebuild the dataset. Last of Module 2.

### Steps
1. Implemented D-004 in detect(): sort findings longest first (ties: earliest start),
   keep each one unless it overlaps one already kept, then sort back into text order.
   Two findings overlap if each starts before the other ends.
2. The card test XPASSed (overlap bug fixed). Removed its xfail. Marked the overlap
   item in PARKING_LOT.md as done.
3. D-005: detect UPI IDs by shape (handle @ letters, NOT followed by ".letters"),
   not by a list of bank handles.
4. Added UPI_PATTERN, make_upi() (username or phone number @ a real-looking handle),
   and tests: UPI with a name, at the end of a sentence, a phone-number UPI, an email
   that must not be a UPI, 100 generated UPI IDs.
5. Rebuilt the dataset: 6 types x 30 cases + 20 trick sentences = 200.
6. pytest: 47 passed. Committed and pushed.

### Learned
- Overlap check: A overlaps B if A.start < B.end and B.start < A.end.
  Touching (one ends where the other starts) is not overlapping.
- Sorting by a pair, e.g. (-length, start): sorts by the first, uses the second for ties.
  The minus sign makes the longest come first.
- `sorted()` returns a new sorted list; `.sort()` sorts the list in place.
- Two lookaheads in a row must BOTH be true.
- A good general rule handles cases I didn't design it for:
  9876543210@ybl matches both PHONE and UPI, and the overlap rule keeps the UPI.

### Confused about
Nothing for now.

### Module 2 complete
The detector finds PHONE, EMAIL, PAN, AADHAAR (Verhoeff), CARD (Luhn) and UPI,
handles overlaps, and every case is covered by tests.

### Next
- Module 3, the scorecard: run detect() on all 200 test cases and get real numbers
  (recall and precision per type). That's Milestone 1.


## Session 14 - 2026-12-17

Goal: measure the detector on all 200 test cases (Module 3 begins).

### Steps
1. Wrote `pii_firewall/scorecard.py`:
   - load_cases(): reads the .jsonl file back (json.loads, the reverse of json.dumps)
   - as_key(): a finding squeezed to (type, start, end), all three must match exactly
   - score(): uses sets to compare planted vs found for every message:
     caught = planted & found, missed = planted - found, false alarms = found - planted
2. Ran it: recall 100.0% (180/180), precision 100.0% (180/180), 0 missed, 0 false alarms.

### Learned
- Three buckets: caught (good), missed (leaks data), false alarm (hides harmless text).
- recall = caught / planted ("did I catch everything?")
  precision = caught / found ("was everything I found real?")
- Sets: `a & b` = in both, `a - b` = in a but not in b.
- `:.1%` formats 0.95 as 95.0%.
- A PERFECT SCORE ON MY OWN TEST DATA IS SUSPICIOUS. The factory and the detector share
  the same assumptions (same formats), so 100% only proves the detector handles what I
  already thought of, not what real people actually type.

### Confused about
Nothing for now.

### Next
- Session 15: write a hand-made "real world" test set WITHOUT looking at the patterns
  (hyphens, brackets, lowercase PAN, etc.), score both sets per type → Milestone 1.


## Session 15 - 2026-12-20

Goal: an honest exam, a hand-written real-world test set the detector wasn't designed for.

### Steps
1. Wrote `pii_firewall/hand_cases.py`: each case is a message + (type, exact text) pairs;
   `to_case()` finds the positions with text.find() and raises an error on typos.
2. The formats came from what I've actually seen: (+91) 98765 43210, 91 98765 43210,
   PAN:ABCPK1234D, Aadhaar with hyphens, masked Aadhaar, two details in one message,
   Hinglish. Valid check digits for Aadhaar/card numbers, all values fake. 34 cases.
3. Added tests: every case loads, every value appears exactly once in its message.
4. Scorecard now reports both sets:
   - Factory set:      recall 100.0%, precision 100.0%
   - Hand-written set: recall 83.9% (26/31), precision 89.7% (26/29)

### What the hand-written set found
- (+91) 98765 43210 and 91 98765 43210: only the last 10 digits found (partial match)
- Aadhaar with hyphens (3396-9886-4580): not found at all, a REAL LEAK
- Worked: PAN stuck to a label, masked Aadhaar (no false alarm), Hinglish

### Learned
- The factory and the detector share my assumptions; real-world cases don't.
  Every miss came from a format I'd seen in real life but never put in the factory.
- A partial match counts as 1 miss + 1 false alarm under strict scoring.
- A partial (value hidden, "(+91)" left showing) is less serious than a leak
  (value fully visible), but strict scoring treats them the same. Parked.
- Don't tune the detector to the exact exam questions, or the exam stops being honest.
  Fix the kind of problem, record before/after, test again with fresh cases later.

### Confused about
Nothing for now.

### Next
- Session 16: per-type score table, D-006 on how to fix the gaps fairly → Milestone 1.


## Session 16 - 2026-12-20 - MILESTONE 1

Goal: per-type scores, fix the gaps fairly, reach Milestone 1.

### Steps
1. Added per-type counts to the scorecard (a dict of dicts; setdefault; a helper
   function inside score()) and a neatly aligned table (f-string alignment :<10, :>8).
2. Hand-written set per type: PHONE 57%/57%, AADHAAR 60%/100%, everything else 100%.
   The 84% average was hiding two weak detectors.
3. D-006: froze a fresh test set of 13 messages BEFORE fixing anything.
4. Fixed the phone prefix: (+91), +91, "91 " (space required) or 0.
   Fixed Aadhaar to accept hyphens, and the validator to remove them.
5. Broke the phone pattern while editing (lost two lines): 9 tests red, phone recall 0%.
   The clues ("prefix + only 5 digits" found) pointed straight to the missing lines.
6. Added tests for the new formats. pytest: 53 passed.
7. Results: factory 100%/100%, hand-written 100%/100% (was 83.9%/89.7%),
   fresh 100%/100% (was 38.5%/50.0%).
8. Wrote README.md with the results and the known limitations.

### Learned
- Averages hide things: per-type scores show where to spend effort.
- Fix the kind of problem, not the specific test cases, then confirm on cases
  you haven't tuned against.
- Reading test failures like clues finds a bug faster than rereading all the code.
- Saying a result's limitations openly makes it more believable.

### Confused about
Nothing for now.

### Next
- Module 4, the coat-check: replace each finding with a placeholder (<PHONE_1>),
  remember the real value, and put it back afterwards.


  ## Session 17 - 2026-12-20

Goal: hide each finding behind a placeholder and restore it exactly (Module 4 begins).

### Steps
1. Wrote `pii_firewall/coatcheck.py`:
   - hide(text, findings): pass 1 front-to-back gives each value a placeholder in
     reading order (<PHONE_1>, <PHONE_2>, <EMAIL_1>...); a repeated value reuses its
     placeholder. Pass 2 back-to-front does the replacing, so earlier positions never shift.
   - restore(text, mapping): swaps every placeholder back to its real value.
2. Demo: "Call 9876543210 or mail help.desk@gmail.com. Again: 9876543210"
   → "Call <PHONE_1> or mail <EMAIL_1>. Again: <PHONE_1>" → restored exactly.
3. Tests: single phone, reading-order numbering, same value same placeholder, types
   counted separately, and hide→restore gives the exact original for all 247 test messages.
4. pytest: 58 passed. Committed and pushed.

### Learned
- Replacing by position must go from the END backwards; replacing from the start shifts
  every later position and cuts the wrong characters.
- Two lookup tables facing opposite ways: value → placeholder (for hiding),
  placeholder → value (for restoring). Like a coat-check's two ledgers.
- The < > brackets stop <PHONE_1> from matching inside <PHONE_10>.
- `sorted(..., reverse=True)` sorts largest first. A function can return two values.

### Noticed (parked)
- Same number in different formats gets two different placeholders.
- Text that already contains "<PHONE_1>" would be wrongly restored.

### Confused about
Nothing for now.

### Next
- Session 18: conversations. "Priya" in message 1 and message 3 must get the same
  placeholder: a vault that remembers across messages, using a session ID.


## Session 18 - 2026-12-20

Goal: remember placeholders across a whole conversation, and keep conversations separate.

### Steps
1. Rewrote the coat-check as a `Vault` class:
   - `__init__` creates empty memory: self.sessions (session_id → ledgers)
   - `_ledgers(session_id)` gets or creates that conversation's 3 ledgers (setdefault)
   - `hide(text, findings, session_id)`: same two passes as before, but the ledgers
     live in the vault, so numbering carries on across messages
   - `restore(text, session_id)`: uses only that conversation's mapping
   This now matches contract 3 exactly.
2. Demo conversation: message 2's new number became <PHONE_2>, a repeated number stayed
   <PHONE_1>, and the AI's reply was restored with real values from earlier messages.
3. Tests: numbering continues across messages, AI reply restored, two users' <PHONE_1>
   stay separate, an unknown session restores nothing, round trip for all 247 messages.
4. pytest: 62 passed. Committed and pushed.

### Learned
- A function forgets everything when it finishes; a class builds an object that
  remembers (its data lives in `self`).
- `__init__` runs once when the object is built. `self` = the object itself; Python
  passes it in automatically.
- A leading underscore (_ledgers) means "internal helper".
- Keeping the mapping INSIDE the vault is safer than passing real values around.
- The most important safety property: the wrong session ID must never restore
  someone else's data.

### Confused about
Nothing for now.

### Next
- Session 19: the vault forgets everything when the program restarts. Store it in
  SQLite (a small database file), and auto-delete old conversations.


  ## Session 19 - 2026-12-20 / 22

Goal: make the vault survive a restart, and forget old conversations.

### Steps
1. D-007: chose SQLite (one file, built into Python) over a JSON file (slow to search)
   and Redis (needs a separate server).
2. Rewrote the Vault's insides as one database table, `mappings`:
   session_id, placeholder, value, kind, created_at, with PRIMARY KEY (session_id, placeholder).
   - `_placeholder_for()`: reuse a value's placeholder in this conversation, or count
     how many of that type exist and insert the next one
   - `restore()`: reads only this conversation's rows
   - `forget_inactive()`: deletes whole conversations whose newest row is too old
   - Default path ":memory:" for tests; the real firewall will use a file.
3. Added vault.db / *.db to .gitignore: the real vault will hold real personal data.
4. All 62 old tests passed WITHOUT changing them. Same contract, new insides.
5. New tests: the vault survives a restart (two Vault objects on one file, using pytest's
   tmp_path), inactive conversations are forgotten (pretend 2 hours passed), active
   ones are kept.
6. pytest: 65 passed. Committed and pushed.

### Learned
- A database stores data as tables you can search quickly. SQL reads like English:
  SELECT ... FROM ... WHERE ...
- ALWAYS pass values with ? placeholders, never build SQL with f-strings.
  Otherwise a message containing SQL could change the command (SQL injection).
- `commit()` makes a change permanent. `fetchone()` = one row, `fetchall()` = all rows.
- A `now=None` parameter lets tests pretend time has passed instead of waiting.
- pytest's `tmp_path` gives each test a fresh temporary folder.
- Keeping the same contract meant swapping the whole storage broke nothing.

### Confused about
Nothing for now.

### Next
- Session 20 (last of Module 4): the parked issue where the same number in two formats
  (9876543210 / 98765 43210) gets two different placeholders.


## Session 20 - 2026-12-22

Goal: the same value in different spellings gets one placeholder. Last of Module 4.

### Steps
1. Wrote normalize(kind, value), a canonical form used only for comparing:
   PHONE → digits only, last 10 (drops +91 / 91 / 0 / brackets / spaces);
   AADHAAR, CARD → digits only; EMAIL, UPI → lowercase; PAN → uppercase.
2. D-008: one placeholder per canonical value; restore uses the FIRST spelling seen.
   Key insight: restore is only ever applied to the AI's reply, never to the user's own
   message, so letter-perfect round-tripping was a test convenience, not a real need.
3. Vault: added a `key` column; lookups now use (session, kind, key). The INSERT names
   its columns so adding a column can't silently shift values. hide() and restore()
   didn't change at all.
4. Tests: 9 normalize examples (parametrize with 3 names), two spellings in one message,
   two spellings across messages, restore uses the first spelling.
5. pytest: 77 passed. Committed and pushed.

### Learned
- Compare by meaning, not spelling: a canonical form is one standard way of writing a
  value, used only as a lookup key.
- Negative slicing: digits[-10:] = the last 10 characters.
- Check what the REAL requirement is before treating a test as sacred.
- Name the columns in INSERT so the command doesn't depend on column order.

### Module 4 complete
hide() replaces findings with placeholders (back to front), numbering carries on across
a conversation, sessions stay separate, the vault survives restarts (SQLite), inactive
conversations are forgotten, and one value = one placeholder whatever its spelling.

### Confused about
Nothing for now.

### Next
- Module 5, the middleman server: the actual firewall that apps send their requests to.


## Session 21 - 2026-12-22

Goal: understand requests and servers; build a fake AI server (Module 5 begins).

### Steps
1. Installed fastapi (write servers), uvicorn (run them), httpx (send requests).
2. Wrote `pii_firewall/fake_ai.py`:
   - POST /v1/chat/completions: same address and response shape as OpenAI's chat API,
     replies "I received: <last message>"
   - every request is saved in RECEIVED; GET /received shows them
3. Ran it with `uvicorn pii_firewall.fake_ai:app --port 8001` and sent a request with curl.
   The fake AI saw the real phone number, because there's no firewall in front of it yet.
4. Opened http://localhost:8001/docs, the interactive docs FastAPI builds automatically.
5. Tests with FastAPI's TestClient (no running server needed): answers 200, echoes the
   last message, records what it received.
6. pytest: 80 passed. Committed and pushed.

### Learned
- Client sends a request (method + address + JSON body), server sends a response
  (status code + JSON body). GET = give me something, POST = process this.
  200 = OK, 404 = no such address, 500 = server broke.
- A decorator like @app.post("/address") means "run this function when a request
  arrives at this address".
- A port is like a flat number: many servers can run on one computer (localhost).
- A fake AI is free, predictable, and lets me see exactly what the AI received.
- Copying OpenAI's exact request/response shape means real OpenAI tools will work
  with my server later.

### Confused about
Nothing for now.

### Next
- Session 22: the firewall server itself: receive a request, hide the personal data,
  forward it to the fake AI, restore the reply.

## Session 22 - 2026-12-22

Goal: the firewall server: hide, forward to the AI, restore the reply.

### Steps
1. Wrote `pii_firewall/server.py` (port 8000):
   - POST /v1/chat/completions: for each message, detect() + vault.hide();
     copies of the messages, so role/model/other settings pass through unchanged
   - forward_to_ai(): the ONE place that talks to the AI (httpx.post, 60s timeout,
     raise_for_status so errors aren't passed on silently)
   - vault.restore() on every choice in the reply
   - UPSTREAM_URL and VAULT_PATH come from environment variables (default: fake AI,
     vault.db), so the real AI later is just a setting, not a code change
   - session ID is "default" for now
2. Ran fake AI (8001) + firewall (8000) + curl in three terminals.
3. BUG: 500 Internal Server Error. The firewall's own terminal showed:
   "SQLite objects created in a thread can only be used in that same thread."
   A web server handles each request on a worker thread; the vault's connection was
   opened by the startup thread. Fixed: check_same_thread=False + a threading.Lock
   so only one request uses the database at a time.
4. Then: the AI saw "Remind Priya at <PHONE_1>, PAN <PAN_1>"; I got the real values back.
5. Tests: swapped forward_to_ai for the fake AI with pytest's monkeypatch, and the vault
   for an in-memory one, using my own @pytest.fixture. AI only sees placeholders,
   user gets real values, no-PII message unchanged, model name passed through.
6. pytest: 84 passed. Committed and pushed.

### Learned
- A 500 error's details are in the SERVER's terminal, not the client's. In a traceback,
  read from the bottom and look for lines in my own files.
- Threads = several waiters serving at once. A shared resource (the database) needs a
  lock so only one uses it at a time. `with self.lock:` releases it automatically.
- Environment variables let you change a program's settings without editing code.
- Keep the outside world (the network call) in one small function, so tests can swap it.
- monkeypatch = a temporary swap inside one test, undone automatically.
- Run the tests before trying by hand: they'd have shown the thread bug faster.

### Confused about
Nothing for now.

### Next
- Session 23: give each conversation its own session ID, so two users never share
  placeholders.

### Demo (2026-12-24)
- Wrote `pii_firewall/demo.py`: type messages one at a time (while True + break on an
  empty line); it prints what I sent, what the AI received, and what I got back.
- Pasting 5 lines at once only fed the first to input(); the rest went to the shell as
  "commands". input() reads one line.
- Everything was hidden correctly, and "Call 98765 43210 again" reused <PHONE_1> from
  an earlier message (same "default" session, the vault remembered).
- FOUND A GAP: "My Aadhaar is 2345-6789-0123" wasn't hidden because its check digit is
  wrong. Correct by design, but a real Aadhaar with one typo would leak 11 of 12 digits.
  Parked for Module 8: use context ("Aadhaar" just before a 12-digit number).


  ## Session 23 - 2026-12-24

Goal: make sure different conversations can never share placeholders.

### Steps
1. Learned the chat API is stateless: the app resends the WHOLE conversation in every
   request, so the firewall sees the full history each time.
2. D-009: a fresh random session (uuid4) for every request, deleted right after.
   No cross-user leaks possible, nothing real kept after the request, apps change nothing.
3. Added Vault.forget_session().
4. Firewall: hides every message in the history, skips messages with no text
   (isinstance(text, str)), restores the reply, and ALWAYS forgets the session in a
   try/finally block, even if the AI request fails.
5. Tests: numbering consistent across a two-turn conversation (including inside the AI's
   earlier reply), vault empty after a request, two users get their own numbers back,
   a message with content None passes through.
6. pytest: 88 passed. Committed and pushed.

### Learned
- Stateless API: no memory on the AI side; the app carries the history.
- Understanding how the system REALLY works let me simplify the design and make it safer.
- uuid4() gives a random ID that practically never repeats.
- try/finally: the finally block runs no matter what (success, return, or error),
  which makes it perfect for cleanup.
- .get() and isinstance() make code safe against unexpected input instead of crashing.
- Why numbering stays consistent: (my sentence here)

### Confused about
Nothing for now.

### Next
- Session 24: point OpenAI's official Python library at my firewall and prove that an
  existing app only needs to change one line.


## Session 24 - 2026-12-24

Goal: prove an existing app can use the firewall by changing one line.

### Steps
1. Installed OpenAI's official Python library (`pip install openai`).
2. Wrote `examples/existing_app.py`: a normal bank-assistant chatbot using the library,
   with ONE change: `OpenAI(base_url="http://localhost:8000/v1", ...)`.
3. Ran it through the firewall: the app got back the real number and PAN; the fake AI
   received "My number is <PHONE_1> and PAN <PAN_1>." (system message passed through too).
4. Noticed /received still held my earlier demo messages: RECEIVED lives in the fake AI's
   memory until it restarts.
5. Test: the official library talks to the firewall inside pytest
   (http_client=the TestClient fixture). The app gets real values, the AI sees placeholders.
6. pytest: 89 passed. Committed and pushed.

### Learned
- A "drop-in replacement" means existing code works after changing one setting:
  here, base_url.
- Copying OpenAI's exact address and response shape (contract 4) is why OpenAI's own
  library accepted my firewall without complaint.
- The library turns JSON into objects: response.choices[0].message.content.
- A server's in-memory data (like RECEIVED) lasts only until the server restarts.

### Confused about
Nothing for now.

### Next
- Session 25: one test with a REAL AI, keeping the API key safe → Milestone 2.

## Session 25 - 2026-12-24 - MILESTONE 2

Goal: the firewall in front of a real AI, with the key kept safe.

### Steps
1. Added .env to .gitignore BEFORE creating .env; checked with `git status` and
   `git check-ignore -v .env`.
2. D-010: the firewall holds the API key (in .env); apps send a dummy key.
3. Firewall now reads UPSTREAM_URL, UPSTREAM_API_KEY, UPSTREAM_MODEL via python-dotenv.
   Fixed the address assumption: Gemini's path is /v1beta/openai, not /v1, so the full
   base address is now a setting and the firewall only adds /chat/completions.
4. Added /debug/last-sent: a copy of the last request sent to the AI. Recorded AFTER
   hiding, so it can only ever contain placeholders.
5. Problems: timeouts and a 500. Narrowed it down link by link: called Gemini directly
   and timed it (`time`): 46 s, then 4 min. Turned off silent retries (max_retries=0):
   no 429, so not rate-limited; the full Flash model was just very slow on the free tier.
   gemini-flash-lite-latest answered in 2.5 s (D-011).
6. Real results: the company-chatbot app got a sensible reply; Gemini received only
   "Priya (<PHONE_1>, PAN <PAN_1>)" and still wrote a correct SMS.

### Learned
- Secrets go in .env, which is ignored BEFORE it's created. Check git status every time.
- "Authorization: Bearer <key>" is how API keys are sent.
- Debug a chain one link at a time: app → firewall → AI. Test the last link directly.
- Measure, don't guess: `time` showed the slowness; max_retries=0 ruled out rate limits.
- OpenAI's library silently retries on some errors, which can hide what's going on.
- External services can be slow or busy for reasons I can't control. That's why
  everything was built and tested against a fake AI first.
- Placeholders keep the KIND of data (<PHONE_1>), so the AI still understands context.

### Parked
- Clear errors instead of a vague 500 when the AI is slow (504) or rate-limited (429).

### Next
- Module 6: streaming, where replies arrive word by word and placeholders get cut in half.


## Session 26 - 2026-12-31

Goal: handle replies that arrive in pieces (Module 6 begins).

### Steps
1. Learned the half-placeholder problem: with streaming, a chunk can end in the middle
   of a placeholder ("<PHO" + "NE_1>"). Restoring each chunk separately would show the
   user the placeholder instead of their real value.
2. Wrote `pii_firewall/streaming.py` → `StreamRestorer`:
   - feed(chunk): glue the chunk to what's pending; if the end looks like the START of
     a placeholder ("<" + capitals/digits/underscores, at the very end), hold that part
     back and release the rest, restored
   - flush(): at the end of the stream, release whatever is still held
   - takes the restore function as a parameter, so it doesn't care where restoring
     happens; it only decides WHEN text is safe to restore
3. Tests: whole reply in one chunk, EVERY split into 2 chunks, EVERY split into 3 chunks
   (~800 combinations), one character at a time, a real "<" isn't held, a lone "<"
   waits for the next chunk, an unfinished placeholder is released at the end.
4. pytest: 96 passed. Committed and pushed.

### Learned
- Streaming = the reply arrives in small chunks as it's written.
- A buffer holds back only what MIGHT be incomplete, and releases it as soon as it's sure.
- `$` in a regex means "end of the text".
- A function can be passed in as a setting (dependency), which makes the class easy
  to test with a fake.
- Testing EVERY split point is stronger than hand-picking a few "tricky" ones.

### Confused about
Nothing for now.

### Next
- Session 27: make the fake AI stream its replies the way real AIs do
  (server-sent events).


  ## Session 27 - 2026-12-31

Goal: make the fake AI stream its replies like real AIs do.

### Steps
1. Learned server-sent events (SSE): the server keeps the connection open and sends
   "data: {json}" lines one after another; each chunk has a "delta" (the next bit of
   text); the stream ends with "data: [DONE]".
2. Rewrote `fake_ai.py`: if the request has "stream": true, it returns a StreamingResponse
   that runs a generator (`yield`), sending the reply 4 characters at a time
   (deliberately awkward). FAKE_AI_DELAY slows it down so I can watch. Without "stream",
   it answers in one piece as before.
3. Watched it with `curl -N` and with `examples/stream_app.py` (OpenAI's library,
   stream=True, printing | between chunks):
   I re|ceiv|ed: |Call| <PH|ONE_|1> o|r ma|il <|EMAI|L_1>| now|
   <PHONE_1> and <EMAIL_1> each arrived in 3 pieces; one chunk ended with just "<".
4. Tests: pieces add up to the full reply, the stream ends with [DONE], no piece ever
   contains a whole placeholder.
5. pytest: 99 passed. Committed and pushed.

### Learned
- A generator uses `yield`: it hands back one piece, pauses, and continues later.
  Perfect for streaming.
- range(start, stop, step): the third number is the step size.
- `print(..., end="|", flush=True)` prints without a new line and shows it immediately.
- A delta is a change: the client glues the deltas together into the full reply.
- My Session 26 test for a lone "<" turned out to be exactly a real case.

### Confused about
Nothing for now.

### Next
- Session 28: the firewall streams too, using StreamRestorer so the user never sees
  half a placeholder.