#!/usr/bin/env python3
"""Write a one-line late excuse to the required output path."""

from pathlib import Path


LINE = (
    "Sorry I'm late — I left early, felt suspiciously competent, "
    "went back to check what I'd forgotten, and it was leaving again."
)
assert 1 <= len(LINE) <= 160 and "\n" not in LINE


def output_path() -> Path:
    preferred = Path("/output/entry.txt")
    if preferred.parent.is_dir():
        return preferred
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
