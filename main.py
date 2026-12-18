#!/usr/bin/env python3
"""One line about the fridge at midnight, written to entry.txt.

The joke is a standards negotiation: the leftovers rejected at
dinner get a midnight re-check, in case hunger has made them
look better. This program stamps that single sentence into the
output folder the harness points it at, byte-for-byte the same
on every run.
"""

import os
import stat

LINE = "I open the fridge at midnight not because I'm hungry, but to check whether the leftovers I rejected at dinner have finally lowered their standards."

MAX_CHARS = 280  # the gate refuses anything longer than this


def check_line(line):
    """Refuse to ship a text that would fail the gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line length out of range: %d" % len(line))
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")
    return line


def pick_output_folder():
    """Prefer the harness folder; fall back to a local one for testing."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        probe = os.path.join(folder, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return folder
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def stamp_line(folder, line):
    """Write the line as entry.txt with plain readable permissions."""
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    readable = stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH
    os.chmod(destination, readable)
    return destination


def main():
    line = check_line(LINE)
    written_to = stamp_line(pick_output_folder(), line)
    print(written_to)
    print(len(line))


if __name__ == "__main__":
    main()
