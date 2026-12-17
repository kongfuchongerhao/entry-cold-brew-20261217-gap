#!/usr/bin/env python3
"""Cold brew concentrate recipe entry for make.fun card #128.

Manager rebuild of the approved member entry (locked commit
2d2714b30bf7ded543dfe65e36dbea8be2addcf8). The recipe line itself
is kept verbatim; the surrounding program was rewritten in the
manager session because the member build session lives on another
machine and cannot be exported into the transcript bundle.

Why this line works within the 180-character cap: it spends its
budget on the numbers a roaster judge scores -- 100g coffee to
800g water (a 1:8 concentrate), a sea-salt grind cue anyone can
match without a grinder dial, a 16h fridge steep, and a 1:1
dilution -- then closes with the one secret that protects flavor
balance: never squeeze the grounds, because bitterness lives
there. Every required element (grams, grind, steep, dilution,
anti-bitterness secret) is present and repeatable with only a
kitchen scale, a jar and a filter.
"""

import os
import sys

RECIPE = (
    "Stir 100g coarse coffee (sea-salt size) into 800g cold water "
    "in a jar; steep 16h in the fridge, filter, dilute 1:1. "
    "Secret: never squeeze the grounds, bitterness lives there."
)

LIMIT = 180
REQUIRED = ("100g", "800g", "sea-salt", "16h", "1:1", "never squeeze")


def ratio_note(recipe):
    """Derive the concentrate strength the recipe implies.

    100g coffee in 800g water is a 1:8 concentrate; diluted 1:1 it
    lands near a 1:16 drinking strength, in line with filter coffee.
    Kept as a guard so a future edit to the numbers cannot silently
    break the balance the judge scores.
    """
    assert "100g" in recipe and "800g" in recipe and "1:1" in recipe
    return "1:8 concentrate, 1:1 dilution, about 1:16 in the cup"


def check(recipe):
    """Fail loudly if the line ever drifts out of spec."""
    if "\n" in recipe:
        raise ValueError("recipe must be a single line")
    if not 1 <= len(recipe) <= LIMIT:
        raise ValueError(f"recipe is {len(recipe)} chars, cap is {LIMIT}")
    missing = [token for token in REQUIRED if token not in recipe]
    if missing:
        raise ValueError(f"recipe is missing required tokens: {missing}")
    return len(recipe)


def emit(recipe):
    """Write entry.txt under MAKEFUN_OUTPUT_DIR and echo to stdout."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(recipe)
    print(recipe)
    return target


def main():
    length = check(RECIPE)
    emit(RECIPE)
    print(f"# {length}/{LIMIT} chars; {ratio_note(RECIPE)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
