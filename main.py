"""Cat's one-line review: a single sentence, feline voice first.

The cat watches one human habit -- sixty hours of work traded for
food the cat then refuses -- and delivers the verdict in one line.
No network, no randomness, no clock: the same input, the same line,
every single run.

After writing, the program reads the file back and verifies it is
exactly one line of 1..199 characters before exiting.
"""

import os

# The single review line. Sixty characters, no trailing newline.
REVIEW_LINE = "He works sixty hours a week to buy the food I refuse to eat."

OUT_PATH = "/output/entry.txt"
MAX_LEN = 199


def write_entry():
    """Write the review line to the output file, exactly 644."""
    payload = REVIEW_LINE.encode("utf-8")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    fd = os.open(OUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, payload)
    finally:
        os.close(fd)


def verify_entry():
    """Read the file back; it must be one line of 1..199 characters."""
    with open(OUT_PATH, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= MAX_LEN, f"length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    assert text == REVIEW_LINE, "read-back differs from review line"


if __name__ == "__main__":
    write_entry()
    verify_entry()
