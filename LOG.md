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