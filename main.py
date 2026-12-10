#!/usr/bin/env python3
"""One Line, One Whole Story - entry 2.

Writes a single one-line tiny story to /output/entry.txt.
Standard library only; no input files, no network, no writes
anywhere except /output.
"""

def build_line():
    """Assemble the story from its three beats: setup, turn, ending.

    The gate is 1-240 characters; the line is built, measured, and
    only then written, so a too-long or empty line can never ship.
    """
    setup = "I shelved other people's stories for thirty years and never wrote my own,"
    turn = "until the girl who returned the same book every Tuesday asked what happens next"
    ending = "\u2014 so I wrote it for her."
    line = " ".join([setup, turn, ending])
    if not 1 <= len(line) <= 240:
        raise ValueError("entry length %d outside the 1-240 gate" % len(line))
    return line


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
