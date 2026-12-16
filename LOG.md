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