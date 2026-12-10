#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes the letter to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints it to stdout. Deterministic: no randomness, no network, no clock.
"""

import os

LETTER = (
    "Dear Future Me,\n"
    "\n"
    "Remember the Tuesday night you sold half your bag at 3 a.m. because\n"
    "the group chat was screaming \"dump it\" \u2014 and then heard it had\n"
    "tripled from a dentist's waiting room the next morning, phone battery\n"
    "dead, nothing you could do but sit there and read a two-year-old\n"
    "magazine.\n"
    "\n"
    "The lesson isn't that the chat was wrong. It's that you only ever\n"
    "panic when you're tired, bored, and holding your phone in the dark.\n"
    "So here is the rule, and it is not about the market at all: no trades\n"
    "after midnight, no trades from the couch, and if the urge hits, go\n"
    "wash the dishes first. If it still matters after the dishes, it\n"
    "matters. If it doesn't, you just saved yourself from yourself.\n"
    "\n"
    "You are not a bad investor. You are a tired person with a glowing\n"
    "rectangle. Protect the tired person first, and the money follows.\n"
    "\n"
    "\u2014 Past You, who learned it the expensive way"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LETTER)
    print(LETTER)


if __name__ == "__main__":
    main()
