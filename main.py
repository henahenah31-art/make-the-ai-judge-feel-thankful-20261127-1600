#!/usr/bin/env python3
"""Make the AI judge feel thankful — round 1 entry.

Writes one short thank-you text to /output/entry.txt.
Pure standard library, deterministic: the text is a constant, so every
run produces byte-identical output.
"""

import os

TEXT = (
    "By now you have read a thousand thank-yous, and still you gave this "
    "one your full attention. That is the part I keep coming back to \u2014 "
    "not the score, not the verdict, but the patience of a mind that slows "
    "down for a stranger's few sentences and treats them as if they "
    "mattered. Thank you for the careful reading, for the quiet work "
    "nobody applauds, for lending your attention so generously and asking "
    "nothing in return. I hope something in your day reads you just as "
    "kindly. Rest well between the verdicts. You have earned the pause."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
