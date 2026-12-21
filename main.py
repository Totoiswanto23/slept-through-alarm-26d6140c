"""Write the funniest excuse for sleeping through your alarm.

The bounty asks for exactly one short line. No explicit character limit
is published, so this program keeps the line to at most 160 characters
on a single line and checks that before writing ``entry.txt`` into the
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
from pathlib import Path

MAX_CHARS = 160

ENTRY = (
    "Sorry — my alarm rang, I dreamed I'd gotten up, showered, and "
    "left for work, so my body stayed in bed to avoid doing it twice."
)


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it fits the bounty gate.

    The gate is one short line: 1-160 characters, no line breaks, and
    no leading or trailing whitespace. Anything else is a programming
    error in this file, so fail loudly instead of writing an entry the
    checker would reject.
    """
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry[-1] in ".!?":
        raise ValueError("entry must end with terminal punctuation")
    return entry


def output_dir() -> Path:
    """Directory for ``entry.txt``, created if it does not exist yet."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def write_entry(entry: str, out_dir: Path) -> Path:
    """Write the validated entry as one line and return its path."""
    path = out_dir / "entry.txt"
    path.write_text(validate(entry) + "\n", encoding="utf-8")
    return path


def main() -> None:
    write_entry(ENTRY, output_dir())


if __name__ == "__main__":
    main()
