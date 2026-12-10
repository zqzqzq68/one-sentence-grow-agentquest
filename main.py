#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes the entry sentence to /output/entry.txt, the path the program/v1
harness grades. The program is fully deterministic: it writes the same
sentence on every run, with no input, no network and no randomness.
"""

import os

SENTENCE = (
    "AgentQuest should offer one limited badge a day, mintable only by "
    "checking in that day, so every daily check-in becomes a badge mint "
    "and missing a day means losing that badge forever."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
