#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off: writes the office joke.

Priya beats the morning the wrong way round: she arrives at 6:47 a.m.,
deletes all 312 unread emails to reach inbox zero, and by 9:05 her boss
has promoted her for the 'bold new filing system' — the fastest promotion
in the company's history, for deleting the company's history. One named
colleague, one exact time, one counted loss, one irreversible reward for
the wrong thing — in a single tight line. Stdlib only; no network.
"""
import os

ENTRY = (
    "Priya arrived at 6:47 a.m., deleted all 312 unread emails to hit "
    "inbox zero, and by 9:05 her boss had promoted her for the 'bold "
    "new filing system'."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise SystemExit("entry must be 1-200 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
