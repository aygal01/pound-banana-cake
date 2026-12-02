"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic: the same bytes
every run. Python standard library only.
"""

import os

RECIPE = (
    "ONE POUND, ONE PERFECT BANANA CAKE\n"
    "Heat oven to 180\u00b0C (350\u00b0F). Butter and flour a 23 cm (9 in) loaf tin.\n"
    "Beat 1 lb (454 g) butter with 1 lb (454 g) sugar until pale, about 4 "
    "minutes. Beat in 1 lb (454 g) eggs, 4 to 5 large, one at a time. Mash "
    "1 lb (454 g) very ripe bananas and stir in. Fold in 1 lb (454 g) "
    "flour, 2 tsp baking powder and a pinch of salt until just combined.\n"
    "Bake 55-65 minutes until deep golden, risen and cracked on top; a "
    "skewer in the centre comes out clean. Cool 10 minutes in the tin, "
    "then turn out. Buttery, tender, damp crumb, smelling of caramelised "
    "banana.\n"
    "VARIATIONS: 1) Choc-chip walnut: fold in 100 g dark chocolate chips, "
    "75 g walnuts. 2) Spiced honey: swap half the sugar for honey, add 1 "
    "tsp cinnamon and nutmeg.\n"
    "TIPS: 1) Moist crumb: use nearly black bananas; underripe fruit dries "
    "the cake. 2) Even rise: keep the oven door shut for the first 40 "
    "minutes. 3) Banana flavour: mash bananas, rest 10 minutes to darken "
    "and sweeten.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
