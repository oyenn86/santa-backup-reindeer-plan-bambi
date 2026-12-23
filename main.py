"""Santa's Backup Reindeer: one-line naming entry."""

import os

LINE = (
    "Meet Plan Bambi, Santa's backup reindeer: part understudy, "
    "part emergency exit, all antlers, and mercifully no glowing nose."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
