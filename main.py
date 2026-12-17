"""Grandma's Funniest One-Liner entry for make.fun.

Writes a single grandma text, at most 120 characters, to
/output/entry.txt using only the Python standard library.
"""

import os

# The punchline ("It worked.") lands the gentle-mischief twist in one
# read: Grandma engineered the phone call she wanted all along.
LINE = (
    "I took the $20 out of your birthday card so you'd call "
    "to ask where it went, dear. It worked. Love, Grandma x"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
