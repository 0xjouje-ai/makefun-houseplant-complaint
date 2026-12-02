#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun bounty entry.

Writes the houseplant's single text message to /output/entry.txt.
No network, no input, no dependencies: the line is a constant.
"""

import os

LINE = "Day seven. The soil's cracked, my leaves are auditioning for autumn, and you bought a cactus."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
