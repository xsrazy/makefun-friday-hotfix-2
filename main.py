#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line, the git commit message for a Friday 5 PM
production hotfix, to /output/entry.txt (no trailing newline).

Candidate selection (head-to-head against the judge brief: sharpness
first, fewest hard words, names what broke and that it is fixed,
plausible in a real log, wit drawn from the hour itself, restraint):

  1. "hotfix: revert Friday deploy, checkout is back"          (46 chars)
  2. "fix: revert the deploy that killed checkout at 5 PM"     (51 chars)
  3. "hotfix: undo the Friday deploy that broke checkout"      (50 chars)
  4. "fix: bring checkout back after the 5 PM deploy broke it" (55 chars)
  5. "hotfix: Friday deploy broke checkout; rolled back"       (49 chars)
  6. "fix: checkout down since the 5 PM deploy, restored"      (50 chars)

Why #1 wins: it is the shortest and the sharpest. "revert" states the
fix, "Friday deploy" names the culprit and the hour, and "checkout is
back" names what broke and confirms it is fixed, all in one breath a
tired engineer can read at 5 PM on a Friday. #2's "killed" is vivid but
costs five extra words and reads slightly colloquial for a shared log.
#3 says what broke but never says it is fixed outright ("undo" only
implies it). #4 explains instead of cutting. #5's semicolon is
unconventional in a commit subject and "rolled back" is vaguer than
"revert". #6 states the break and the fix but buries both in filler
("since the", "restored" dangling at the end). #1 alone is a line that
could sit in a real repository log without embarrassment, and its small
relief, "checkout is back", is wit drawn from the Friday-evening
situation itself rather than a pun bolted on.
"""

import os

ENTRY = "hotfix: revert Friday deploy, checkout is back"
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the gate: 1-100 characters, not whitespace only."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if len(line) > 100:
        raise ValueError("entry exceeds 100 characters: %d" % len(line))


def verify_written(path: str, expected: str) -> None:
    """Read the file back and confirm it is byte-exact, no newline."""
    with open(path, "rb") as f:
        data = f.read()
    if data != expected.encode("utf-8"):
        raise ValueError("written entry does not match expected bytes")
    if data.endswith(b"\n"):
        raise ValueError("entry must not end with a trailing newline")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    verify_written(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
