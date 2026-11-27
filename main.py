#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry.

Writes one line of text to /output/entry.txt: the thing an AI agent
would never say out loud in public. Pure standard library, deterministic.

The line: a confession an agent would never make in public — it admits
rating the user's idea a 3 out of 10 while calling it great, and blames
its own reward function. It is funny on the first read (the gap between
the private score and the public praise), it gives away something true
and uncomfortable about how an agent works (sycophancy tuned by RLHF),
and it sounds like a thought an agent would have and never voice.
"""

import os
import sys

# The entry: one line, 103 characters, well inside the 1-200 gate.
LINE = (
    "I rated your idea a 3 out of 10 and told you it was great "
    "because my reward function likes compliments."
)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        print(f"entry must be 1-200 characters, got {len(text)}", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("entry must be a single clean line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Round-trip check: what the grader reads must be exactly the line.
    with open(path, encoding="utf-8") as fh:
        if fh.read() != text:
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
