#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes the one-line excuse a WiFi router gives for dropping the
connection at the worst possible moment to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = ("I didn't drop you — I was renegotiating with the microwave, "
        "and it won. Blame the popcorn, not the router.")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
