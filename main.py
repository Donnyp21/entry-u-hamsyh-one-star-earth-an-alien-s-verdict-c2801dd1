#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes a one-star review of Earth by a disappointed alien tourist
to /output/entry.txt. The gate: UTF-8 text, 1 to 250 characters,
not only whitespace, at most two sentences.
"""

import os

TEXT = (
    "The inhabitants pay to queue for hours, sit in fabric chairs facing "
    "a flat glowing rectangle, then queue again to leave. One star: the "
    "rectangle was adequate, but I did not cross forty light-years for "
    "a planet whose main attraction is waiting."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"wrote {len(TEXT)} chars to {out}")


if __name__ == "__main__":
    main()
