#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: writes one recipe to entry.txt.

Pure Python 3 stdlib, no network, no reads outside the repo.
The recipe is a single deterministic constant: a toast-based,
10-minute, high-protein student breakfast (runny fried eggs,
melty cheesy toast soldiers, warm baked beans), cooked with one
pan and a hob from basic-fridge ingredients.
"""
import os

RECIPE = """Cheesy Egg Toast Soldiers with Beans

Serves 1. Ready in 10 minutes. About 24g protein per serving.

Ingredients:
- 2 slices bread
- 2 eggs
- 30g grated cheddar
- 200g baked beans (half a tin)
- 1 tsp butter or oil
- Salt, pepper and a pinch of paprika

Steps:
1. Warm the beans in a small pan over low heat, then keep warm.
2. Melt the butter in a frying pan over medium heat.
3. Crack in the eggs and fry for 2-3 minutes, until the whites set and the yolks stay runny.
4. Toast the bread, pile the cheddar on one slice so it melts, then cut both slices into soldiers.
5. Plate the eggs with the toast soldiers and warm beans, season with salt, pepper and paprika, and dip away.
"""


def main():
    text = RECIPE
    assert isinstance(text, str)
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
