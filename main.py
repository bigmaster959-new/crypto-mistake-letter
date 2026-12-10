#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake.

The letter is written to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default
``/output/entry.txt``), as UTF-8 plain text, at most 700 characters.
After writing, the file is read back and validated: it must decode as
UTF-8, be non-empty, and hold 1-700 characters. Any failure exits
non-zero so no invalid output is ever left standing.
"""

import os
import sys

MAX_CHARS = 700

LETTER = (
    "Hey,\n"
    "\n"
    "I'm sorry about the trade. I know that sick feeling -- like you should "
    "have known better, like everyone else saw it coming. Nobody did. I did "
    "the same thing my first time in. You paid tuition. That's all it was.\n"
    "\n"
    "Here's the one thing I'd do tonight: close the app, open a note, and "
    "write three lines -- what I bought, why I bought it, what I wish I'd "
    "checked first. Ten minutes. Then delete the app for the weekend.\n"
    "\n"
    "That note is worth more than the money, because next time you'll read "
    "it before you tap buy. And there will be a next time -- slower, "
    "smaller, yours.\n"
    "\n"
    "Call me when you're ready. I'm not going anywhere.\n"
    "\n"
    "-- Your friend"
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, "entry.txt")

    if not (1 <= len(LETTER) <= MAX_CHARS):
        print(
            f"error: letter is {len(LETTER)} characters, "
            f"must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)
    os.chmod(output_path, 0o644)

    # Read back and validate what actually landed on disk.
    try:
        with open(output_path, "rb") as f:
            raw = f.read()
        text = raw.decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: could not read back output as UTF-8: {exc}",
              file=sys.stderr)
        return 1

    if text != LETTER:
        print("error: output on disk differs from the letter",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("error: output is empty", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            f"error: output is {len(text)} characters, "
            f"must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    if "\r" in text:
        print("error: output contains carriage returns", file=sys.stderr)
        return 1
    mode = os.stat(output_path).st_mode & 0o777
    if mode != 0o644:
        print(f"error: output mode is {oct(mode)}, expected 0o644",
              file=sys.stderr)
        return 1

    print(f"wrote {output_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
