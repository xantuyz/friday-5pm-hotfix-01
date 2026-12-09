#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the hotfix commit message -- to entry.txt
inside the output directory, followed by a single trailing newline.
"""

import os
import sys

LINE = "fix: 5 PM deploy logged everyone out; logins restored before the weekend"


def main() -> int:
    if len(sys.argv) > 1:
        outdir = sys.argv[1]
    else:
        outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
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
