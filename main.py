#!/usr/bin/env python3
"""Write a one-line, two-star Yelp review of instant noodles."""

import os


ENTRY = (
    "★★☆☆☆ Third pack this week, boiled at 2 a.m. in an unwashed mug "
    "while my essay is due at nine — basically a cry for help with a "
    "seasoning packet, and yes, he'll be back again tomorrow."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
