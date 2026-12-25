#!/usr/bin/env python3
"""The Pudding Bowed Out - entry for make.fun's The 2 AM Fridge Excuse.

The brief: one line, at most 15 words, the funniest excuse a smart
fridge gives at 2 AM when all the snacks are gone. The gate wants
UTF-8 text of 1 to 100 characters at /output/entry.txt.

The angle: a fridge whose door alarm is begging, not applause, and a
pudding that mistook the beeping for a curtain call. Helplessness
from the fridge, a fresh stage metaphor, and every word earning its
place inside twelve words.
"""

import sys
from pathlib import Path

LINE = "That beeping was me begging, not applause. The pudding bowed and left."

MAX_WORDS = 15
MAX_CHARS = 100


def validate(line: str) -> tuple[int, int]:
    """Check the line against the brief and the gate; return its size."""
    if not line.strip():
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words, over the {MAX_WORDS}-word cap")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} characters, over the {MAX_CHARS}-char gate")
    lowered = line.lower()
    if "beeping" not in lowered:
        raise ValueError("the fridge's own voice (its beeping) is missing")
    if "pudding" not in lowered:
        raise ValueError("no snack is named, so nothing is gone")
    return len(words), len(line)


def write_entry(line: str) -> Path:
    """Write the line where the grader looks, with a local fallback."""
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main(argv: list[str]) -> int:
    words, chars = validate(LINE)
    print(f"{LINE}  ({words} words, {chars} chars)")
    if "--check" in argv:
        print("check ok: single line, within word and character caps")
        return 0
    written = write_entry(LINE)
    print(f"wrote {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
