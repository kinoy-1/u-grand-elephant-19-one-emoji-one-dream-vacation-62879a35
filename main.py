"""One Emoji, One Dream Vacation.

Writes exactly one emoji to /output/entry.txt: the aurora borealis,
the dream of standing under a northern-lights sky in the far north.
"""

import os

EMOJI = "\U0001F30C"  # 🌌 MILKY WAY (aurora night sky)


def _gate_ok(text):
    """Mirror the competition gate: UTF-8, 1-8 chars, not only whitespace."""
    return 1 <= len(text) <= 8 and text.strip() != ""


def main():
    if not _gate_ok(EMOJI):
        raise ValueError("entry fails the gate: must be 1-8 non-blank chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)
    # Self-check: read back exactly what was written.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != EMOJI or not _gate_ok(written):
        raise ValueError("entry.txt does not hold exactly the chosen emoji")


if __name__ == "__main__":
    main()
