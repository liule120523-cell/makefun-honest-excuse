#!/usr/bin/env python3
"""Write one honest excuse for a missed deadline.

Craft notes: the joke works by shrinking a grand failure to one small,
specific act of avoidance -- three days spent polishing slide one --
then letting the closing reversal land: panic, not the worker, finally
took over management at 11:47 p.m. The confession is flat and
self-aware rather than dramatic, which is what makes it sound like
something a real person might actually tell a boss: it owns the delay,
names the exact procrastination, and asks for no sympathy it has not earned.
"""

import os
from pathlib import Path

LINE = (
    "Sorry it's late: I polished slide one for three days and called it "
    "'almost there' until panic clocked in at 11:47 p.m. and finally managed me."
)


def validate(line: str) -> None:
    """Check the line satisfies the one-line entry constraints."""
    assert 1 <= len(line) <= 280, f"length out of range: {len(line)}"
    assert "\n" not in line and "\r" not in line, "must be exactly one line"
    for detail in ("slide one", "three days", "almost there", "11:47", "panic clocked in"):
        assert detail in line, f"missing key detail: {detail}"
    assert line.endswith("finally managed me."), "unexpected ending"
    assert line.startswith("Sorry it's late:"), "must open with the apology"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "  " not in line, "no double spaces"
    assert 15 <= len(line.split()) <= 40, "keep it a single breath, not a paragraph"


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
