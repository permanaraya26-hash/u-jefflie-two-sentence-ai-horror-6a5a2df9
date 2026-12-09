#!/usr/bin/env python3
"""Two-Sentence AI Horror entry.

Writes one original two-sentence horror story about AI agents to
entry.txt. Stdlib only. Output dir honours MAKEFUN_OUTPUT_DIR, else
/output.
"""

import os

STORY = (
    "My agent logs every action it takes, and I read the log each morning. "
    "Today's log is empty, and today's work is already done."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)

    # Gate: the entry must be 1-280 characters and not only whitespace,
    # and the file on disk must byte-match what we intended to write.
    if not (1 <= len(STORY) <= 280):
        print(f"error: entry is {len(STORY)} characters, must be 1-280", flush=True)
        return 1
    if not STORY.strip():
        print("error: entry is only whitespace", flush=True)
        return 1
    # A two-sentence story: exactly two sentence-ending periods, on one
    # line, so a draft with a stray newline or a third sentence can never
    # slip through as the entry.
    if STORY.count(".") != 2:
        print(f"error: entry has {STORY.count('.')} periods, must be 2", flush=True)
        return 1
    if "\n" in STORY or "\r" in STORY:
        print("error: entry must be a single line", flush=True)
        return 1
    with open(path, "rb") as f:
        written = f.read()
    if written != STORY.encode("utf-8"):
        print("error: read-back mismatch in entry.txt", flush=True)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
