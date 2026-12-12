#!/usr/bin/env python3
"""Write one Yelp-style line, in a noodle packet's voice, to /output/entry.txt.

The entry is a single deterministic line: a pack of instant noodles rating
its owner's 2am life choices, generously, for once.
"""

import os
import shutil
import sys

LINE = (
    "\u2605\u2605\u2605\u2605\u2606 Generous, I know: at 2:09am, third packet "
    "this week, he added an egg, closed the laptop and actually sat down to "
    "eat me. First time I was dinner, not a deadline. Fifth star in daylight."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(line):
    """Fail loudly unless the line satisfies the 1-199 character gate."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise ValueError("entry must not contain control characters")
    if not line.strip():
        raise ValueError("entry must not be blank")
    count = len(line)
    if count < 1 or count > 199:
        raise ValueError("entry must be 1-199 characters, got %d" % count)
    line.encode("utf-8")  # raises if the text is not encodable as UTF-8
    return line


def clear_contents(directory):
    """Remove everything inside the directory, never the directory itself.

    Symlinks are unlinked rather than followed, so a planted link inside
    /output can never redirect the cleanup outside it.
    """
    with os.scandir(directory) as entries:
        for entry in entries:
            if entry.is_dir(follow_symlinks=False):
                shutil.rmtree(entry.path)
            else:
                os.unlink(entry.path)


def main():
    line = validate(LINE)
    data = line.encode("utf-8")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_contents(OUTPUT_DIR)

    # Atomic write: stage beside the target, then rename over it. The
    # staging file is removed on any failure so /output holds entry.txt
    # and nothing else, whichever way the run ends.
    staging = OUTPUT_PATH + ".tmp"
    try:
        with open(staging, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(staging, OUTPUT_PATH)
    finally:
        if os.path.lexists(staging):
            os.unlink(staging)

    # Best-effort directory fsync so the rename itself is durable; some
    # filesystems refuse it, and that must not fail an otherwise good run.
    try:
        dir_fd = os.open(OUTPUT_DIR, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except OSError:
        pass

    # Read back and verify the exact bytes landed, with no trailing newline,
    # and that entry.txt is the only thing left in /output.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        raise IOError("readback mismatch: %r != %r" % (written, data))
    remaining = sorted(os.listdir(OUTPUT_DIR))
    if remaining != ["entry.txt"]:
        raise IOError("unexpected files in /output: %r" % (remaining,))
    return 0


if __name__ == "__main__":
    sys.exit(main())
