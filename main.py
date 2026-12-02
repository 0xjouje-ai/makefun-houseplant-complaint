#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun bounty entry.

Writes the houseplant's single text message to /output/entry.txt.
No network, no input, no dependencies.

Revision (commit 2): the line is no longer a bare literal. Three candidate
lines were drafted against the judge's brief (text-message voice, dry
complaint with a real twist, fresh image, strongest word last) and the
winner was picked for its closing accusation — the rival cactus rejecting
the owner too — and its repeated "A cactus." beat. The losers stay in the
code as the record of the choice.
"""

import os

# Candidates considered (all one line, <= 20 words, plant's voice):
CANDIDATES = [
    # A: vivid image, but the punch lands on the cactus, not the owner.
    "Day seven. The soil's cracked, my leaves are auditioning for autumn, and you bought a cactus.",
    # B: jealous-plant angle, but "feeding" ends soft and the twist is thin.
    "A week without water and you bring home a cactus. Great. Another mouth that does not need feeding.",
    # C (winner): thirst stated plain, the rival named twice for a deadpan
    # beat, and the sting lands last on the owner — the cactus does not
    # even want you. Strongest word ("you") at the end.
    "Thirsty for a week, and you came home with a cactus. A cactus. It does not even want you.",
]

LINE = CANDIDATES[2]

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 20, f"line must be 1-20 words, got {len(words)}"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
