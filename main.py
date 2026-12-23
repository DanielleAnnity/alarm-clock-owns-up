"""The alarm clock's excuse for not waking you, in its own words.

Writes one line to /output/entry.txt (OUTPUT_DIR changes the folder for local runs).
"""

import os
from pathlib import Path

SET_FOR = "6:30 P.M."
CONFESSION = (
    f"You set me for {SET_FOR} I noticed at midnight, but you looked so peaceful. "
    "I figured I'd tell you in the morning."
)


def in_clock_voice(text: str) -> bool:
    """The clock speaks as "I" to "you" and saves its confession for the last word."""
    return " me " in text and " you " in text and text.endswith("in the morning.")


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
