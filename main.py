#!/usr/bin/env python3
"""Alarm Clock Review entry for make.fun.

Deterministic, stdlib only. Writes the one-line review to entry.txt.
"""

from pathlib import Path

LINE = "Five stars: my alarm doesn't wake me, it evicts me at 6:30, then rents me back my own bed in nine-minute snooze installments."


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")

    output_root = Path("/output") if Path("/output").is_dir() else Path("output")
    output_root.mkdir(parents=True, exist_ok=True)
    (output_root / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
