#!/usr/bin/env python3
"""Write one line to /output/entry.txt: the excuse after
"it works on my machine" when it clearly does not work anywhere else.

Deterministic: the same line, byte for byte, on every run.
"""

import os

LINE = (
    "because my laptop has an undocumented .env from 2021 that prod "
    "never got, and the CTO was screen-sharing at 3:04 a.m. when it died."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
