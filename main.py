#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (or $OUTPUT_DIR/entry.txt). Stdlib only, deterministic,
no network, no reads outside this repository.
"""

import os

RECIPE = """FLUFFY DONUTS - 1 KG HIGH-PROTEIN FLOUR

Ingredients: 1,000 g high-protein flour, 11 g instant yeast, 110 g sugar, 16 g salt, 2 eggs (100 g), 560 ml warm milk (35\u00b0C), 90 g soft butter, 1 tsp vanilla, oil for frying.

1. Mix flour, yeast, sugar, salt. Add eggs, vanilla, milk; knead 10 min until smooth, then knead in butter 5 min until dough passes the windowpane test.
2. Cover; proof 60-75 min at 28-30\u00b0C until doubled.
3. Roll 1.5 cm thick, cut rings, rest 30 min until puffy.
4. Fry at 175\u00b0C, 60-75 sec per side, until golden; drain on a rack.
Toppings: (1) Vanilla glaze: 200 g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip warm donuts. (2) Cinnamon sugar: toss hot donuts in 150 g sugar + 2 tsp cinnamon.
Tips: (1) Hold oil at 175\u00b0C - cooler oil turns donuts greasy, hotter burns outside, raw inside. (2) Never rush the proof; under-proofed rings stay dense and will not rise. (3) Rest dough 10 min before shaping so strong-flour gluten relaxes; eat same day or warm 10 sec to stay soft."""

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
