#!/usr/bin/env python3
"""One line to your boss you'd never send (max 200 characters)."""

import os

ENTRY = (
    "When you pinged me at 2 a.m. for final_v7_REAL, called it urgent, "
    "then gave your nephew the promotion for my idea with your name on it, "
    "I realized I am just your insomnia on payroll."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 200


def validate(entry: str) -> None:
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry is {len(entry)} characters, limit is {MAX_LENGTH}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
