#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards (make.fun).

Writes one structured recipe card to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): a real late-night dish from cupboard
staples, with exact ratios, a step-by-step method a bleary cook can
follow in one pass, and one non-obvious pro tip.

The dish rescues the three things every pantry holds -- a tin of
beans, a tin of tomatoes, and the end of a loaf -- and turns them
into smoky beans on crisp toast with a fried egg on top.

Standard library only, deterministic, no network.
"""
import os
from pathlib import Path

CARD = """\
MIDNIGHT PANTRY RESCUE: SMOKY BEANS ON TOAST (serves 1, 12 min)
You need: 1 tin (400 g) white beans, drained; 1/2 tin (200 g) chopped
tomatoes; 1 tbsp olive oil; 2 garlic cloves, sliced; 1 tsp smoked
paprika; 1/2 tsp chilli flakes; 1 tsp sugar; 1/2 tsp salt; 2 thick
slices of bread; 1 egg; 1 tsp vinegar or lemon juice.
1. Warm oil on medium heat. Fry garlic and chilli 60 seconds, pale
gold, never brown.
2. Stir in paprika 10 seconds, then tomatoes, sugar, salt. Simmer
4 minutes, until a spoon leaves a trail.
3. Add beans plus 3 tbsp of their tin liquid. Simmer 4 minutes,
crushing a third of the beans so the sauce turns creamy.
4. Meanwhile toast the bread hard; fry the egg 2 minutes, yolk runny.
5. Off the heat, stir in vinegar. Taste, add a pinch more salt if
flat. Pile beans on toast, top with egg, eat at once.
Pro tip: vinegar goes in last, off the heat -- earlier it cooks away,
now it wakes up the whole tin-can taste in one bite."""

MIN_CHARS = 600
MAX_CHARS = 950  # brief's target band; hard gate cap is 1000


def main() -> None:
    assert MIN_CHARS <= len(CARD) <= MAX_CHARS, len(CARD)
    assert CARD.strip(), "card must not be blank"
    assert "\n" in CARD, "card must span several lines"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(CARD + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(f"wrote {out} ({len(CARD)} chars)")


if __name__ == "__main__":
    main()
