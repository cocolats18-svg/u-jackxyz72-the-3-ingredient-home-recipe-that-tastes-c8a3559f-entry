#!/usr/bin/env python3
"""Write one 3-ingredient recipe line to /output/entry.txt."""

import os

LINE = (
    "Pan-sear salmon fillet, brown butter and lemon: crisp the skin in "
    "foaming brown butter, squeeze lemon over at the end \u2014 silky, "
    "golden, tastes like a \u00a340 plate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
