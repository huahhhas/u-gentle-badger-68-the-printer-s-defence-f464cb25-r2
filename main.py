#!/usr/bin/env python3
"""The Printer's Defence — one line, spoken by the printer itself."""
import os

LINE = (
    "Your honour, I ate one page, not your deadline — I've blinked "
    "'low toner' since March, but nobody here reads anything until "
    "it's five minutes too late."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "the gate allows 1 to 200 characters"
    print(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
