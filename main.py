#!/usr/bin/env python3
"""Entry for make.fun bounty "Four Words, One Room: The Line You Said Out Loud".

Prints one quoted line said out loud in a room, preceded by at most one
sentence of setup. Standard library only.
"""

SETUP = "The judge asked if I could be impartial."
LINE = '"Your Honor, I already decided he did it."'

MAX_CHARS = 140


def entry_text() -> str:
    """The whole entry: setup line, then the quoted line."""
    return "\n".join((SETUP, LINE))


def main() -> None:
    text = entry_text()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    print(text)


if __name__ == "__main__":
    main()
