#!/usr/bin/env python3
"""make.fun entry: One Pound, One Perfect Banana Cake (u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)."""
import sys

ENTRY = """The cake my grandmother baked every Sunday — the one that emptied the table before the tea was poured. 1 lb (454g) each: plain flour, soft butter, caster sugar, beaten eggs, very ripe mashed bananas. Cream butter and sugar until pale, 4 min. Beat in eggs one at a time, then bananas and 1 tsp vanilla. Fold in flour, 2 tsp baking powder, a pinch of salt. Spoon into a lined 900g loaf tin. Bake 170C fan (180C) 55-60 min until golden and fragrant, a skewer coming out with moist crumbs, the kitchen smelling of caramelised banana before the timer goes. Cool 10 min in the tin, then on a rack. Variations: (1) Chocolate swirl - fold 100g dark choc chips and 2 tbsp cocoa into half the batter. (2) Walnut crumble - scatter 50g chopped walnuts and 2 tbsp brown sugar on top before baking. Tips: (1) Bananas must be black-spotted - under-ripe means a dry cake. (2) Never over-mix once the flour is in, or the crumb turns tough. (3) Don't open the oven before 45 min or the cake sinks in the middle."""

if __name__ == "__main__":
    assert len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, over the 1000 cap"
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
