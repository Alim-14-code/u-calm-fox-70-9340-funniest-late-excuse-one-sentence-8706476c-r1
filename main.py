"""Funniest late excuse, one sentence: writes a single funny excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 the elevator held me hostage between floors and forced "
    "me to listen to its hold music on loop until I agreed to rate it five stars."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
