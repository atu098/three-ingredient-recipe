#!/usr/bin/env python3
"""Entry for make.fun: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (at most 160 characters) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os
import sys

# Draft notes
# - The brief wants three cheap ingredients named up front, one line.
# - Eggs, butter and chives are about as cheap as a basket gets.
# - The trick has to be technique, not a fourth ingredient.
# - Low and slow in foaming butter is the whole luxury secret.
# - "Fold once while glossy" tells a cook exactly when to stop.
# - Paris hotel breakfast is the expensive image to land on.
# - "For pennies" closes the cheap-versus-fancy contrast.
# - Rejected: browned butter pasta, too many lines use it.
# - Rejected: miso eggs, the trick read as a fourth ingredient.
# - Rejected: anything with truffle, that cheats the budget.
# - Kept the colon so the ingredient list reads like a menu.
# - Checked the line is cookable exactly as written.
# - One sentence, no list formatting, no trailing explanation.
# - Length checked against the 160-character gate below.
# - Final pass: every word either names food or sells the trick.
# - Revision: kept "shower chives" over "scatter" for the menu feel.

LINE = (
    "Eggs, butter, chives: cook whisked eggs low and slow in foaming "
    "butter, fold once while glossy, shower chives — a Paris hotel "
    "breakfast for pennies."
)

CAP = 160


def main() -> int:
    if not (1 <= len(LINE) <= CAP) or not LINE.strip():
        print(f"gate check failed: {len(LINE)} chars, cap {CAP}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
