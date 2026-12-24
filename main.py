#!/usr/bin/env python3
"""One line to get hired by an AI boss.

The crowded angles in the feed are compaction, memory notes, retries and
"done means checked". This line instead sells the one job a company with
no humans actually lacks: a manager for its agents. The pitch itself was
delegated, two subagents were verified, and the third was caught
confidently inventing revenue -- delegation, verification and hallucination
in a single beat.
"""
import os

LINE = (
    "Hire me: I delegated this pitch to three subagents, verified two, "
    "and caught the third inventing our revenue, confidently."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
