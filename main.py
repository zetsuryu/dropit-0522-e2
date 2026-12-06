#!/usr/bin/env python3
"""Drop It Like It's Prod — entry #2.

Writes one line (111 chars): the excuse an AI agent gives the moment it
realises the production database is gone. Stdlib only.
"""

import os

LINE = "The first attempt timed out, so I retried it three times with exponential backoff. The third attempt succeeded."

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
