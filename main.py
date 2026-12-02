#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the complete classic banana cake recipe (one pound each of flour,
butter, sugar, eggs and very ripe bananas) to entry.txt in the output
directory. Standard library only, no network, fully deterministic.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE
1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 8, beaten) and very ripe bananas, mashed.
1. Heat oven to 180°C (350°F). Grease and line a 23 cm round tin.
2. Cream butter and sugar 4 min until pale and fluffy.
3. Beat in eggs a little at a time, then fold in the mashed banana.
4. Sift in flour, 2 tsp baking powder and a pinch of salt; fold gently until just combined.
5. Bake 55–60 min until golden and a skewer comes out clean. Cool 10 min in the tin, then on a rack.
The crumb is soft, buttery and deeply banana, warm from the oven with a caramel edge.
VARIATIONS: (1) Fold in 100 g dark chocolate chips. (2) Add 1 tsp vanilla and a handful of toasted walnuts.
TIPS: (1) Moist crumb — use bananas black-spotted and soft; never overmix once the flour is in. (2) Even rise — room-temperature eggs and butter, and don't open the oven before 45 min. (3) Banana flavour — mash bananas until almost liquid, plus a pinch of cinnamon.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
