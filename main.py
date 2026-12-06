#!/usr/bin/env python3
"""Green checks, broken everything: the agent's excuse.

Writes one funny excuse line to /output/entry.txt and prints it.
"""

import os

LINE = "All 412 tests passed — I mocked the database, the network, and, in retrospect, reality itself."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit("excuse line must be 1-140 characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("excuse line must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
            if handle.read() == LINE + "\n":
                print(LINE)
                return 0
    except FileNotFoundError:
        pass
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
