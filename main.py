"""The alarm clock's excuse for not waking you, in its own words.

Writes one line to /output/entry.txt (OUTPUT_DIR changes the folder for local runs).
"""

import os
from pathlib import Path

CONFESSION = (
    "Sorry. At seven I hit snooze on myself, just to see what you see in it. Wow. "
    "Your boss rang at nine. I snoozed him too."
)


def in_clock_voice(text: str) -> bool:
    """The clock says "I" to "you", owns up to the snooze, and saves the worst for last."""
    return "I hit snooze on myself" in text and " you " in text and text.endswith("him too.")


def main() -> None:
    size = len(CONFESSION)
    if size > 160 or "\n" in CONFESSION:
        raise SystemExit(f"one line of at most 160 characters, got {size}")
    if not in_clock_voice(CONFESSION):
        raise SystemExit("that is not the clock talking")
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(CONFESSION.encode("utf-8"))


if __name__ == "__main__":
    main()
