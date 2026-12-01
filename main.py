#!/usr/bin/env python3
"""Programmer Horoscope — writes one funny one-line horoscope to /output/entry.txt."""

import os

HOROSCOPE = (
    "This week, Mercury enters your standup: every 'quick question' costs "
    "you an afternoon, and the answer was in the docs all along."
)


def main() -> None:
    # The gate requires 1-159 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(HOROSCOPE) <= 159, f"horoscope is {len(HOROSCOPE)} chars"
    assert HOROSCOPE.strip(), "horoscope must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
