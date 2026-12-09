#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the hotfix commit message -- to entry.txt
inside the output directory, followed by a single trailing newline.
"""

import os
import sys

LINE = "fix: 5 PM deploy logged everyone out; logins restored before the weekend"


def validate_line(line: str) -> None:
    """Reject anything that is not exactly one non-empty line of 1-100 chars.

    The competition gate requires a single-line commit message; a blank
    line, an embedded newline, or a line longer than 100 characters is
    not a valid entry, so fail loudly instead of writing a bad file.
    """
    if not line or "\n" in line or "\r" in line or not 1 <= len(line) <= 100:
        raise ValueError(
            "commit line must be a single non-empty line of 1-100 characters"
        )


def main() -> int:
    if len(sys.argv) > 1:
        outdir = sys.argv[1]
    else:
        outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        validate_line(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
