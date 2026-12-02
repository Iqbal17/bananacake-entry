"""One Pound, One Perfect Banana Cake — decision record.

Candidate approaches weighed before writing the recipe:

1. Classic creamed-butter pound style (CHOSEN). Butter and sugar are
   creamed until pale and doubled, eggs beaten in one at a time, mashed
   banana stirred in, flour folded in last. Wins on the judge's criteria:
   it is the most "classic" banana cake a home baking editor recognises,
   the creaming step gives the most concrete, checkable sign of an even
   rise ("pale and doubled"), and butter carries the banana flavour and
   the caramelised aroma better than any other fat. Its only cost is
   needing soft butter and a few minutes of beating, which a beginner can
   follow from the timings given.

2. Oil-based banana cake. Oil makes a reliably moist crumb with less
   technique and no creaming, and the batter comes together in one bowl.
   Rejected: it is not a classic pound cake — the brief is built on one
   pound of butter, and an oil cake cannot use that pound of butter at
   all. It also gives a softer, less buttery flavour, so the cake sounds
   less delicious, and it removes the creaming step that best proves an
   even rise to a beginner.

3. Brown-butter and brown-sugar style. Browning the butter and using
   dark brown sugar adds toffee notes and a deeper banana aroma, and it
   sounds impressive. Rejected: browning butter is a fiddly, burn-prone
   step for a first-time baker, and the darker batter hides the golden
   doneness signs the recipe must give. Its flavour gain is real but
   small next to very ripe bananas, and it costs clarity — the criterion
   ranked above deliciousness.

The chosen creamed-butter pound style therefore wins: most classic,
clearest steps with visible signs, and the most delicious-sounding crumb.
"""

import os

RECIPE = (
    "ONE-POUND BANANA CAKE\n"
    "1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (8), "
    "very ripe bananas (4). Plus 2 tsp baking powder, 1 tsp vanilla, "
    "pinch of salt.\n"
    "Heat oven to 170°C (340°F); grease and line a 23 cm (9 in) round tin.\n"
    "Cream butter and sugar 4 min until pale and fluffy. Beat in eggs one "
    "at a time, then vanilla. Mash bananas smooth; stir in. Fold in flour, "
    "baking powder and salt in two parts; stop when no flour shows.\n"
    "Bake 55–65 min until deep golden and a skewer comes out clean. Cool "
    "15 min, then turn out.\n"
    "Tender, buttery crumb, smelling of caramelised banana and vanilla; "
    "every bite is deep, sweet banana.\n"
    "Variations: 1) Chocolate — swap 50 g flour for cocoa, add 100 g choc "
    "chips. 2) Spiced walnut — add 1 tsp cinnamon, 100 g chopped walnuts.\n"
    "Tips: Moist — nearly black bananas; their sugars keep the crumb damp. "
    "Even rise — cream until pale and doubled, trapping air. Flavour — "
    "mash bananas smooth; slices hide in pockets and never flavour the "
    "whole cake.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
