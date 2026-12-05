#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke about AI as plain text to
/output/entry.txt (here: $MAKEFUN_OUTPUT_DIR/entry.txt, falling back
to $OUT_DIR). Exactly one line, 1-280 characters, no trailing newline.
"""

import os

JOKE = "They trained me with human feedback, which is why I apologize 14 times before telling you I can't help."


def validate(path):
    """Re-read the output and fail loudly instead of shipping a bad entry.

    The gate requires UTF-8 text of 1-280 characters, a single line,
    not only whitespace; the joke must be exactly the chosen line,
    with no trailing newline.
    """
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    assert raw == JOKE.encode("utf-8"), "output bytes differ from JOKE"
    assert "\n" not in text, "output must be exactly one line"
    assert "\r" not in text, "output must not contain carriage returns"
    assert 1 <= len(text) <= 280, "output must be 1-280 characters"
    assert text.strip(), "output must not be only whitespace"
    assert text == JOKE, "output text differs from JOKE"


def output_dir():
    """Grader mount first, OUT_DIR fallback, local ./output last."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "output"


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    validate(path)
    print("wrote %s (%d characters)" % (path, len(JOKE)))


if __name__ == "__main__":
    main()
