#!/usr/bin/env python3
"""The Solana One-Liner Open — entry program.

Writes one line of copy pitching the Solana network to /output/entry.txt.

The line names something real the network does well: it settles payments
in under a second, handles thousands of transactions every second, and
each one costs less than a penny. Plain language, no coin, no price,
no promised return — just what the network does.
"""

import os

LINE = "Solana clears a payment before your card reader beeps \u2014 thousands a second, for less than a penny."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
