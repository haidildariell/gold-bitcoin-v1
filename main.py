#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text answering, a year from today,
whether gold or Bitcoin is the better store of value, and why.
Standard library only, fully deterministic: the same line every run.
"""

import os

ENTRY = (
    "Gold wins in a year: central banks buy 1,000+ tonnes annually, "
    "and its low volatility beats Bitcoin's; "
    "the risk is real yields rising."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
