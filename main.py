#!/usr/bin/env python3
"""Write one bathroom-mirror note for a partner/housemate.

The joke is a tiny domestic victory lap: three small things that
usually go wrong in a shared bathroom all went right this morning,
so the note celebrates the two of them as functioning adults --
then signs off warm, because it is a note for someone loved,
not a performance review.
"""

import os

# The three morning wins, in the order you'd notice them.
WINS = (
    "Toothpaste cap's back on",
    "toilet seat's down",
    "coffee's hot",
)

PUNCHLINE = "look at us, functioning adults before 8"
SIGN_OFF = "Love you."


def build_note() -> str:
    """Assemble the single-line note and check the gate limits."""
    note = f"{', '.join(WINS)} \u2014 {PUNCHLINE}. {SIGN_OFF}"
    if not 1 <= len(note) <= 140:
        raise ValueError(f"note is {len(note)} characters, outside 1-140")
    if "\n" in note or not note.strip():
        raise ValueError("note must be one non-blank line")
    if note != " ".join(note.split()):
        raise ValueError("note must read cleanly at a glance, single-spaced")
    return note


def main() -> None:
    note = build_note()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(note + "\n")


if __name__ == "__main__":
    main()
