"""One Pound, One Perfect Banana Cake.

Writes a complete classic banana cake recipe, built on one pound each
of flour, butter, sugar, eggs and very ripe bananas, to /output/entry.txt.

No external dependencies, no network, no secrets.
"""

import os

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")

RECIPE = (
    "ONE POUND BANANA CAKE\n"
    "Cream 1 lb (454 g) soft butter and 1 lb (454 g) sugar 4 minutes until "
    "pale and fluffy. Beat in 1 lb (454 g) eggs, about 9, one by one. Mash "
    "1 lb (454 g) very ripe bananas, about 4, until almost smooth. Fold in "
    "the banana, then 1 lb (454 g) flour, 2 tsp baking powder and a pinch "
    "of salt, until no dry streaks show. Heat the oven to 350F (180C), "
    "butter and line a 9-inch round tin, spoon in the batter and bake 55-60 "
    "minutes, until a skewer comes out clean and the top springs back. "
    "Cool 15 minutes in the tin before turning out. Soft, buttery, golden "
    "crumb, warm smell, deep honeyed banana taste.\n"
    "Variations: (1) Fold in chopped walnuts and cinnamon. (2) Swirl 3 tbsp "
    "cocoa through half the batter for a marbled cake.\n"
    "Tips: (1) Moist crumb: weigh the bananas and stop mixing once the "
    "flour disappears. (2) Even rise: room-temperature eggs and butter, "
    "keep the oven shut for the first 40 minutes. (3) Banana flavour: mash "
    "the bananas well, add vanilla, use the ripest fruit."
)


def check_recipe() -> None:
    # The entry must stay a complete one-pound recipe: five 454 g
    # ingredients, method, variations and tips, in a single text.
    assert 900 <= len(RECIPE) <= 1000, len(RECIPE)
    for marker in ("454 g", "Variations:", "Tips:"):
        assert marker in RECIPE, marker


def main() -> None:
    check_recipe()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
