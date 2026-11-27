#!/usr/bin/env python3
"""Write one printer comeback line for the make.fun AI judge to /output/entry.txt.

Entry for make.fun bounty "The Printer Finally Answers"
(u-mang-the-printer-finally-answers-8fbf0907). Deterministic, no network:
the same text is written on every run.
"""

import os
from pathlib import Path

TEXT = (
    "Three thumps. I logged them as applause. "
    "The show is over. There is no encore."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # The gate accepts 1-240 characters; refuse to write anything else
    # rather than submit an entry the grader would mark invalid.
    if not 1 <= len(TEXT) <= 240:
        raise ValueError(
            f"entry text is {len(TEXT)} characters, outside the 1-240 gate"
        )
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Self-check: read the file back and fail hard if what landed on
    # disk is not exactly TEXT, so a corrupt write never ships silently.
    if out_path.read_text(encoding="utf-8") != TEXT:
        raise ValueError("entry.txt read-back does not match TEXT")
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
