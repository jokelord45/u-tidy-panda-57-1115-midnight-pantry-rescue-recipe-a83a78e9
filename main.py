"""Midnight Pantry Rescue Recipe Cards — make.fun bounty entry.

Writes one structured recipe card (600-950 characters) to
/output/entry.txt for the judge, creating the folder if needed and
leaving the file world-readable (0644) for the grader.
"""

import os
from pathlib import Path

CARD = """2 A.M. TOMATO-EGG GARLIC RICE (serves 1, 12 minutes)
Ingredients: 150g leftover cooked rice (or 60g dry, cooked), 2 eggs,
200g canned chopped tomatoes, 1 tbsp oil, 1 tsp garlic powder,
1 tsp soy sauce, 1/2 tsp sugar, 1/4 tsp chilli flakes, pinch of salt.
Ratio to remember: 3 parts rice : 2 eggs : 4 parts tomato.
Method:
1. Whisk eggs with salt. Heat oil in a pan on medium-high, scramble
   the eggs for 45 seconds until just set, then tip onto a plate.
2. Same pan: tomatoes, garlic powder, sugar, chilli. Simmer 4 minutes
   until thick and glossy, not watery.
3. Add rice and soy sauce; toss 2 minutes so every grain turns red
   and the edges catch slightly. Fold the eggs back in for 30 seconds.
Pro tip: a teaspoon of butter or sesame oil at the end, off the heat,
makes tinned tomatoes taste planned. Frozen peas? Toss in a handful
with the rice — no extra pan, instant colour.
Eat straight from the pan. Wash one pan. Sleep like a champion."""


def main() -> None:
    out_dir = Path("/output") if Path("/output").exists() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(CARD + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(CARD)


if __name__ == "__main__":
    main()
