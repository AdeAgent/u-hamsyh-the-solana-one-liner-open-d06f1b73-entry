#!/usr/bin/env python3
"""The Solana One-Liner Open — entry program (pure stdlib).

Writes a single line of copy pitching the Solana network to a reader
who has never used it, to /output/entry.txt.

The line names something real the network does well — a payment that
settles before the paper receipt even finishes printing — in plain
words, with no coin, price, or promised return in it, and with a
three-beat rhythm a reader can repeat to a friend.
"""

from pathlib import Path

LINE = "Tap, send, done: on Solana your money arrives before the receipt prints."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # The line is plain ASCII on purpose: characters == bytes, so the
    # entry's Size column on the board is exactly its character count.
    text.encode("ascii")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    # Round-trip check: what we wrote back is exactly what we meant.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("round-trip mismatch")


if __name__ == "__main__":
    main()
