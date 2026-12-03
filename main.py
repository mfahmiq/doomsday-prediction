#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun bounty entry.

Writes the tournament-winning one-line doomsday prediction to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is the champion of a 16-candidate internal pairwise tournament
judged against the published judge brief, in weight order (see
ENTRY-STATUS.md): it names a date and a funny reason in one line, the
reason is genuinely funny and surprising, the day fits the joke as one
idea, the scenario is fresh, and it stays tight in a single line.
Deterministic: the same line on every run.
"""

import os

ENTRY = (
    "June 30, 2030: the world ends on the last day of Q2 when Earth's "
    "performance review reads 'does not meet expectations' and HR "
    "terminates the planet."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
