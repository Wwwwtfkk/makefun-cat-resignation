"""The Cat's One-Line Resignation Letter: one line to /output/entry.txt."""
import os

# Formal resignation: overtime yowling, management litter box.
LINE = (
    "Dear human, I resign: the 6 a.m. yowling was overtime, the litter "
    "box was management, and the dog got promoted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
