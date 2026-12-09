#!/usr/bin/env python3
"""Entry for make.fun bounty "Four Words, One Room: The Line You Said Out Loud".

Prints one quoted line said out loud in a room, preceded by at most one
sentence of setup. Standard library only.
"""

SETUP = "The judge asked if I could be impartial."
LINE = '"Your Honor, I already decided he did it."'


def main() -> None:
    print(SETUP)
    print(LINE)


if __name__ == "__main__":
    main()
