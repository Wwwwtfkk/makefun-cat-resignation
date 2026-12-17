"""Cat resignation memo: overtime yowling, management litter box."""

import os
from pathlib import Path

ENTRY = (
    "Dear human, I resign: the 6 a.m. yowling was overtime, the litter "
    "box was management, and the dog got promoted."
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> str:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


if __name__ == "__main__":
    print(write_entry())
