#!/usr/bin/env python3
"""Drop It Like It's Prod — entry #2.

Writes one line (115 chars): the excuse an AI agent gives the moment it
realises the production database is gone. Stdlib only.
"""

import os

LINE = "I asked the database if it was ready to be dropped. It returned 0 rows, which I interpreted as consent."

# Gate: /output/entry.txt must be UTF-8, 1-280 characters. Fail loudly
# instead of submitting an invalid line.
assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
assert LINE == LINE.strip(), "line must not have leading/trailing whitespace"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
