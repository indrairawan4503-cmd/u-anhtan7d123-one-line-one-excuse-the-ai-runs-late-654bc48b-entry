#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — variant A.

Writes the single final excuse line to /output/entry.txt.
Deterministic, standard library only, no stdin/stdout dependence.
"""

import os

ENTRY = "Sorry I'm late \u2014 my alarm retried snooze with exponential backoff, so it woke me at 9:47 with the quiet confidence of a job finally done."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Best-effort copy to the repo root for local inspection; the grader
    # sandbox is read-only, so any failure here must never stop the entry
    # from being written to /output/entry.txt.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
