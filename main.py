#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line to /output/entry.txt: the note a neglected houseplant
leaves for the person who forgot to water it. Polite on the surface —
"take your time" — cutting underneath: the leaves have memorised the
exact shape of every "tomorrow" and haven't forgotten a single one.
One concrete plant detail (the leaves), the plant's own weary voice,
no explanation of the joke.
"""

import os

ENTRY = (
    "Take your time \u2014 my leaves have memorised the exact shape of "
    "your 'tomorrow', and they haven't forgotten a single one."
)

# The competition gates entry.txt at 1-200 characters (line + newline),
# and the judge reads a single line: no newline may hide inside it.
# Both are enforced here so a bad line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
