"""One-liner entry: the excuse blurted out after wiping the database.

The script produces the single output file the bounty gate expects: one
excuse line in ``entry.txt`` inside the output directory, with no trailing
newline. It first checks the line against the gate (a single non-blank
line of at most 140 characters), then writes it, then reads the file
back to prove the bytes on disk are exactly the line it meant to write.
"""

import os
import sys

LINE = "The delete took 0.03 seconds. The restore is already running \u2014 our last backup is from 2019."

MAX_LINE_LENGTH = 140


def resolve_output_dir():
    """Return the output directory from MAKEFUN_OUTPUT_DIR, or /output.

    When the variable is set it must hold a non-blank absolute path; a
    blank or relative value is a configuration mistake, so fail loudly
    instead of quietly writing somewhere unexpected.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw is None:
        return "/output"
    value = raw.strip()
    if not value:
        raise ValueError("MAKEFUN_OUTPUT_DIR is set but blank")
    if not os.path.isabs(value):
        raise ValueError("MAKEFUN_OUTPUT_DIR must be an absolute path")
    return value


def validate_line(line):
    """Reject any line the output gate would reject; return it unchanged."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry line must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must fit on a single line")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_LINE_LENGTH)
        )
    return line


def write_entry(line, output_dir):
    """Write the line to entry.txt with no trailing newline."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return path


def verify_entry(path, line):
    """Read entry.txt back and confirm it matches the intended line."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("entry.txt does not match the intended line")
    return written


def main():
    line = validate_line(LINE)
    path = write_entry(line, resolve_output_dir())
    verify_entry(path, line)
    print("wrote %d characters to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
