#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line - make.fun entry (program/v1).

Writes one sales line to /output/entry.txt: a life jacket pitched, dead
straight, to a goldfish who keeps insisting he can swim. Deterministic:
no input, no network, no randomness.
"""
import os

ENTRY = "Life jacket, only $14.99 \u2014 for the goldfish who keeps insisting he can swim. One size fits all, bright orange, floats even when he doesn't."


# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 199
# characters, not whitespace-only, a single line. Fail loudly here
# instead of submitting a line the gate would reject.
if not 1 <= len(ENTRY) <= 199:
    raise ValueError(f"entry must be 1-199 characters, got {len(ENTRY)}")
if not ENTRY.strip():
    raise ValueError("entry must not be whitespace-only")
if "\n" in ENTRY or ENTRY != ENTRY.strip():
    raise ValueError("entry must be a single line with no surrounding whitespace")
if any(ord(c) < 32 for c in ENTRY):
    raise ValueError("entry must not contain control characters")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Authoritative copy next to this program (best effort: the gate only
    # reads /output/entry.txt, so a read-only checkout must not fail us).
    here = os.path.dirname(os.path.abspath(__file__))
    written = []
    try:
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
        written.append(os.path.join(here, "entry.txt"))
    except OSError:
        pass
    # Read back every copy we wrote and fail loudly if one differs: a
    # silent partial write would hand the gate a different line.
    for path in ["/output/entry.txt"] + written:
        with open(path, encoding="utf-8") as f:
            if f.read() != ENTRY:
                raise ValueError(f"read-back mismatch in {path}")
    print(ENTRY)

if __name__ == "__main__":
    main()
