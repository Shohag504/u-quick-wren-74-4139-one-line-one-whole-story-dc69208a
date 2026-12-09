#!/usr/bin/env python3
"""One Line, One Whole Story.

Writes a single line holding a complete tiny story to entry.txt:
someone in it (Ada), something changing (two cups become one),
and an ending that lands (the second cup was for the silence, not for him).
"""

import os
import sys

STORY = (
    "Every morning for forty years, Ada set two cups on the table; "
    "this morning she set one, drank it slowly, and finally understood "
    "the second cup was never for him at all \u2014 it was for the silence."
)

# Short, valid fallback used only if STORY ever fails validation.
BACKUP = (
    "At eighty, Rosa sold the house, kept the key, and moved into the room "
    "above the bakery, where the smell of bread did the remembering for her."
)


def problems(text):
    """List every gate rule the text breaks (empty means it passes)."""
    found = []
    if not text or not text.strip():
        found.append("blank")
    if len(text) < 1 or len(text) > 240:
        found.append("length %d not in 1..240" % len(text))
    if "\n" in text or "\r" in text:
        found.append("more than one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        found.append("not UTF-8")
    return found


def valid(text):
    """Gate: 1-240 characters, UTF-8, a single non-blank line."""
    return not problems(text)


def normalise(text):
    """Collapse any stray line breaks or doubled spaces to single spaces."""
    return " ".join(text.split())


def main():
    text = normalise(STORY)
    if not valid(text):
        print("error: story fails gate: %s" % "; ".join(problems(text)),
              file=sys.stderr)
        text = normalise(BACKUP)
    if not valid(text):
        print("error: no valid story line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
