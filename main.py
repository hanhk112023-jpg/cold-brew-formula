"""A 3-minute cold brew concentrate formula in one short recipe.

A 1:5 coffee-to-water concentrate (100g to 500g) is the ratio home
brewers can repeat on a kitchen scale without maths. Coarse grounds
and a 16-hour room-temperature steep extract sweetness before the
bitter compounds arrive. Diluting 1:1 over ice lands at drinking
strength. The pro secret is the one beginners break: squeezing the
grounds forces out the harsh, bitter fines, so the recipe ends by
forbidding it.
"""

import os
import sys

RECIPE = (
    "100g coarse-ground coffee + 500g cold water in a jar; stir, "
    "steep 16h at room temp, filter; dilute 1:1 over ice. "
    "Secret: never squeeze the grounds, it releases bitterness."
)
MAX_CHARS = 180


def check_recipe(recipe: str) -> None:
    if not 1 <= len(recipe) <= MAX_CHARS:
        raise ValueError("the recipe must be 1 to 180 characters")
    if "\n" in recipe or not recipe.isascii():
        raise ValueError("the recipe must be one ASCII line")


def main() -> int:
    check_recipe(RECIPE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(RECIPE)
        os.chmod("/output/entry.txt", 0o644)
    except OSError as problem:
        print(f"entry.txt not written: {problem}", file=sys.stderr)
    print(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
