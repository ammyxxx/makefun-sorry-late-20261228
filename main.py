"""Produce the late-reply apology as a one-line entry.txt."""

import os
from pathlib import Path


APOLOGY = (
    "Sorry, I sent you a reply in my head and spent all day annoyed "
    "that you never replied."
)


def write_entry() -> Path:
    destination = Path(os.getenv("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(APOLOGY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(write_entry().read_text(encoding="utf-8").strip())
