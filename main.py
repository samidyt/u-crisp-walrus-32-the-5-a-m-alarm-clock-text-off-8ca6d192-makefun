#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — make.fun entry.

Writes one short funny line: the text an alarm clock would send its
owner at 5 A.M., ending with a period, to entry.txt in the output dir.
"""
import os
from pathlib import Path

ENTRY = (
    "I learned to text because screaming at you at 5 A.M. "
    "was starting to feel impersonal."
)


def check_gate(text: str) -> None:
    """Fail loudly rather than emit an entry the gate would reject."""
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end with a period"


def main() -> None:
    check_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
