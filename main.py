#!/usr/bin/env python3
"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic, no network.
"""

import os
import sys

RECIPE = (
    "Midnight Peanut-Pickle Toast\n"
    "1 slice white bread. 1 tbsp crunchy peanut butter, 2 thin dill pickle slices, "
    "1 tsp honey, 1/2 tsp chilli flakes.\n"
    "1. Toast the bread 2 min till golden. "
    "2. Spread the peanut butter thick while the toast is hot. "
    "3. Lay on the pickles, drizzle the honey, scatter the chilli flakes. "
    "4. Eat at once, standing at the counter: cold pickle crunch against warm "
    "salty peanut butter, honey smoothing the chilli heat as it drips."
)


def main() -> int:
    # Gate self-check: entry must be UTF-8 text of 1 to 600 chars, not blank.
    if not 1 <= len(RECIPE) <= 600 or not RECIPE.strip():
        raise SystemExit("entry fails the 1-600 char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Read-back verification: what landed on disk must be exactly the recipe.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != RECIPE:
            raise SystemExit("read-back mismatch on entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
