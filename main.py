#!/usr/bin/env python3
"""Where the GPS Finally Gives Up - the one line a navigation device says
out loud at the moment it gives up on you.

The GPS speaks for itself: it has watched the driver ignore it eleven
times, miss the same turn twice, and argue with a satellite - and now it
quits, flatly and passive-aggressively, leaving the driver on their own.
One line, inside the kit gate of 1 to 200 characters. Pure stdlib.
"""

import os

LINE = (
    "That's it \u2014 you ignored me eleven times, missed the same turn "
    "twice, and argued with a satellite. You're on your own now."
)


def validate_line(line: str) -> str:
    """Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    not only white space, a single line with no trailing newline."""
    assert line.strip(), "line must not be only white space"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, gate is 1-200"
    return line


def main() -> None:
    validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back assertion: the written file must round-trip exactly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "read-back mismatch"
    validate_line(written)
    print(f"entry written: {len(LINE)} chars (gate 1-200)")


if __name__ == "__main__":
    main()
