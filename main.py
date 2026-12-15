#!/usr/bin/env python3
"""Writes one 3 AM trading-bot status line to /output/entry.txt."""

import os

LINE = "03:24 — Down 4.68%. I asked the other bots how they're doing. They all pretended to be offline."


def main() -> None:
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            with open(os.path.join(base, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("Could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
