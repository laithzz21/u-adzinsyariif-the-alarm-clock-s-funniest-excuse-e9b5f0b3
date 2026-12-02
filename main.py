"""Write a one-line excuse spoken by an alarm clock."""

import os
from pathlib import Path

MAX_CHARS = 100
ENTRY = "I did ring — you hit snooze nine times, so I took it personally and clocked out."


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def validate(text):
    assert text.strip() == text, "entry must not have surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "\t" not in text and "  " not in text, "entry must use single spaces"
    assert all(char.isprintable() for char in text), "entry must be printable"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-100 characters"


def main():
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    encoded = ENTRY.encode("utf-8")
    path.write_bytes(encoded)
    read_back = path.read_bytes()
    assert read_back == encoded, "read-back mismatch"
    validate(read_back.decode("utf-8"))


if __name__ == "__main__":
    main()
