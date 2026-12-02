#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry (program/v1).

Writes a single original final-boss name, and nothing else, to
<MAKEFUN_OUTPUT_DIR>/entry.txt (or ./output/entry.txt when the
environment variable is unset).

Standard library only; fully deterministic.
"""

import os

BOSS_NAME = "The Final Verdict"


def main() -> None:
    # Self-check the competition gate: 1-60 characters, not only whitespace.
    if not (1 <= len(BOSS_NAME) <= 60) or not BOSS_NAME.strip():
        raise ValueError("boss name fails the 1-60 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(BOSS_NAME + "\n")


if __name__ == "__main__":
    main()
