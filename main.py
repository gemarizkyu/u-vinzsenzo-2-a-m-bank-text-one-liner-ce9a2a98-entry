"""2 A.M. Bank Text: One Liner (make.fun).

Writes a single-line 2 A.M. text from a bank account to its owner,
right after an impulse purchase, to /output/entry.txt.
Deterministic: no network, no model calls, no randomness, no clock.
The line is 134 characters, inside the 1-179 character gate.
"""

import os

LINE = (
    "hi, it's your savings account. again. $320 inflatable hot tub "
    "at 2:11 a.m., balance $4.07. i was for rent. i was literally named RENT."
)


def main() -> None:
    # Gate self-check: one line, 1-179 characters, not only whitespace.
    assert 1 <= len(LINE) <= 179 and LINE.strip() and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
