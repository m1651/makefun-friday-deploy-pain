#!/usr/bin/env python3
"""Write one original line about deploying code on a Friday."""

import os

LINE = (
    "I deployed Friday at 4:59 and adopted an incident: "
    "it cries at 3am, ignores sleep training, and calls me on-call."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except PermissionError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
