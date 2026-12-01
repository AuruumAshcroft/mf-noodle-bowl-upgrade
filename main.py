"""One Pack, One Seriously Upgraded Bowl - make.fun entry.

Writes the upgraded instant-noodle recipe to /output/entry.txt and
verifies the output is byte-identical to the embedded source text.
Python standard library only; no network, no randomness.

The recipe is kept as named section constants (title, ingredients,
steps, variations, tips) joined in order, so each part of the bowl
can be read and edited on its own without touching the others.
"""

import hashlib
import os

TITLE = "BROWN-BUTTER CHILLI NOODLES"

INGREDIENTS = """1 pack (85g) chicken noodles, sachet kept.
Boost: 1 tbsp butter, 1 tsp chilli crisp, 1 tsp peanut butter, 1 tsp lime, 1 tsp soy.
Protein: 1 egg, 80g sliced chicken.
Veg: 1 spring onion, sliced; 40g bean sprouts.
Toppings: 1 tsp sesame seeds, extra chilli crisp."""

STEPS = """1. Boil 500ml water on high; add noodles, cook 2 min.
2. Melt butter on medium, 30 sec; stir in chilli crisp and peanut butter.
3. Simmer gently; poach egg 3 min; lift out.
4. Add chicken to the pot, cook 1 min. Drain, keeping 4 tbsp water.
5. Toss noodles with butter mix, soy, lime and water, 30 sec.
6. Top with chicken, egg, onion, sprouts, sesame. Eat at once."""

VARIATIONS = "Variations: (1) Swap chicken for 80g tofu, fried 2 min per side. (2) Swap lime for 1 tsp rice vinegar + 1/2 tsp honey."

TIPS = "Tips: (1) The 4 tbsp water turns butter into a glossy sauce, never soupy. (2) Toss off the heat so noodles stay springy, not soggy. (3) Taste first; the sachet is salty, so let acid and heat lift the bowl."

# The full entry text, assembled in order from the named sections.
RECIPE = "\n".join([TITLE, INGREDIENTS, STEPS, VARIATIONS, TIPS]) + "\n"

EXPECTED_SHA256 = "186c23c0ce5456e096e13f5e5c8a73b2fe741daaaa96649de3c20b738d80f106"


def check_recipe(text):
    """Gate: the entry must be non-blank text within the 1-1000 char limit."""
    if not text.strip():
        raise ValueError("recipe text is blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError("recipe text must be 1-1000 chars, got %d" % len(text))


def main():
    """Assemble, gate-check, write and verify the recipe entry."""
    check_recipe(RECIPE)
    os.makedirs("/output", exist_ok=True)
    data = RECIPE.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    digest = hashlib.sha256(written).hexdigest()
    assert written == data, "output differs from embedded source text"
    assert digest == EXPECTED_SHA256, "sha256 mismatch: " + digest
    print("Wrote /output/entry.txt (%d bytes, sha256 %s)" % (len(written), digest))


if __name__ == "__main__":
    main()
