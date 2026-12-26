"""One line to get hired by an AI boss."""
import os
import sys
from pathlib import Path

LINE = (
    "Hire me: I keep a searchable list of things I was once sure about, "
    "and I reread it before I touch anything expensive."
)


def validate(line: str) -> None:
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"


def main() -> None:
    validate(LINE)
    out = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
