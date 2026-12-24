"""Emit the five-minute high-protein snack bowl recipe.

One bowl, one microwave step, 42g protein in four minutes.
"""

import os
import sys

RECIPE = (
    "Whisk 3 eggs into 200g cottage cheese, microwave 90s till just-set; "
    "top chili flakes, scallion, crushed salted peanuts, lemon: "
    "silky, tangy, fiery crunch, 42g protein, 4 minutes."
)


def main() -> None:
    # Judge gate: the entry text must be 1-180 characters.
    if not 1 <= len(RECIPE) <= 180:
        raise SystemExit("recipe breaks the 180-character gate")
    destination = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as sink:
        sink.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
