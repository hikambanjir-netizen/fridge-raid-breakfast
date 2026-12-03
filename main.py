"""Fridge Raid Breakfast entry: writes one complete 10-minute, high-protein
student breakfast recipe to /output/entry.txt. Pure stdlib."""

import os

RECIPE = """The Fridge-Raid Stack

You need (1 serving):
- 2 eggs
- 2 slices of bread
- A big handful of frozen spinach (about 60g)
- 3 tbsp Greek yogurt
- 1 tsp butter or oil
- Salt, pepper and a pinch of chilli flakes

1. Melt the butter in a pan over medium heat. Tip in the spinach and cook for 2 minutes until wilted, then push it to one side of the pan.
2. Crack both eggs into the pan and fry for 2-3 minutes, until the whites are set and the yolks are still runny. Season with salt and pepper.
3. Toast the bread while the eggs cook. Spread the yogurt thickly over each slice.
4. Pile the spinach onto the toast, slide an egg on top of each slice, and scatter over the chilli flakes.

About 25g protein per serving. Ten minutes, one pan, zero washing-up guilt."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(RECIPE)

# Self-check: the sealed gate needs 1-1000 UTF-8 characters, not only whitespace.
with open(path, encoding="utf-8") as f:
    written = f.read()
assert 1 <= len(written) <= 1000 and written.strip(), "entry.txt fails the gate"
print(f"wrote {path}: {len(written)} chars")
