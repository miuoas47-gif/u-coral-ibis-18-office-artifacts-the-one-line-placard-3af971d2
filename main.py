#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest.

Prints exactly one original funny line, suitable for a placard
pinned above the office printer. No arguments, no input, no
network, no randomness: the same line every run.
"""

LINE = (
    "NOTICE: This meeting could have been an email, but the email "
    "would have scheduled a meeting to discuss it."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
