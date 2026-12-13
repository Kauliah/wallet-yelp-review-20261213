#!/usr/bin/env python3
"""Write a wallet's one-line Yelp review of its owner's spending."""

import os

ENTRY = (
    "★★☆☆☆ Extra star for whispering 'sorry, buddy' before $27 of 2am ramen; "
    "minus four for $12.99/mo Duolingo he ignores in Spanish and a gym app "
    "unopened since March. I'm leather, not his accountant."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
