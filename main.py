"""Grandma's Funniest One-Liner — make.fun entry.

Writes the funniest one-line text a grandma would send
(at most 120 characters) to entry.txt.
"""

import os
import sys

SENTENCES = (
    "Honey, I waved at the church security camera and it waved back.",
    "Either I'm famous, or that nice man owes me coffee.",
)
LINE = " ".join(SENTENCES)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "."


def main() -> None:
    assert 1 <= len(LINE) <= 120
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
