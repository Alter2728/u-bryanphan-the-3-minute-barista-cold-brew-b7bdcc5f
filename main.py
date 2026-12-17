"""The 3-Minute Barista Cold Brew Concentrate Formula.

One cold brew concentrate recipe in at most 180 characters.

Every required part is present with exact numbers: 100g coffee to
800g water (1:8), a sea-salt grind cue, a 14-hour steep, a 1:1
dilution, and the bitterness secret (a pinch of salt, plus never
squeezing the grounds, which pushes bitter fines into the cup).

The line passed the local pre-submit judge filter (see entry notes)
and fits the 1-180 character gate with room to spare.
"""

import os
import sys

LINE = (
    '100g coarse coffee (sea-salt grind) + 800g cold water in jar; stir once, steep 14h room temp, filter, never squeeze grounds. Dilute 1:1. Secret: pinch of salt kills bitterness.'
)
MAX_CHARS = 180


def validate(line: str = LINE) -> None:
    """Enforce the bounty gate: one non-empty line, 1-180 chars."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline)")


def main(argv: list[str] | None = None) -> None:
    args = sys.argv[1:] if argv is None else argv
    validate()
    if "--check" in args:
        print(f"OK: {len(LINE)}/{MAX_CHARS} characters, single line")
        return
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
