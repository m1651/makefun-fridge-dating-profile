#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile -- a make.fun entry.

The fridge is the only witness who sees the whole arc: Sunday's
virtuous meal prep, Wednesday's condiment-and-one-egg reality, and
the 2 a.m. takeout eaten standing in its light. The line below is
written in the fridge's earnest dating-profile voice, with the
punchline saved for the final image only a fridge could report.
"""

import os

# One sentence, one breath: optimism, collapse, lonely punchline.
LINE = (
    "Looking for love: Sunday he meal-preps like a monk; by Wednesday "
    "it's nine hot sauces, one egg, and cold takeout eaten alone in my "
    "light at 2 a.m."
)


def write_entry():
    """Write the line to /output/entry.txt, falling back to ./entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        # Sandbox without a writable /output: keep the entry local.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    write_entry()
