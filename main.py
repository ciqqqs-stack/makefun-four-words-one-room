#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line to /output/entry.txt: one sentence of context, then
the sentence actually said out loud to a room and immediately
regretted, quoted as speech.

Python 3.13, standard library only, deterministic: the same line,
every run.
"""

import os

# One context sentence, then the quoted line, on a single line.
# The stammered repeat is the point: the regret has to be audible
# in the line itself, not explained by the context.
LINE = (
    "My first week, the lift doors opened on a full meeting room. "
    '"Oh \u2014 sorry, wrong floor. I was looking for the stairs. '
    'The stairs. Yeah."'
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate is 1 to 140 characters of UTF-8 text, not only
    # whitespace; refuse to write anything that would fail it.
    text = LINE.strip()
    if not 1 <= len(text) <= 140 or not text.strip():
        raise SystemExit(f"entry is {len(text)} chars, outside 1-140")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
