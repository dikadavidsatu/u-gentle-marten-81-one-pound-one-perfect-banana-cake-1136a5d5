"""One Pound, One Perfect Banana Cake.

Writes a complete classic banana cake recipe, built on one pound each
of flour, butter, sugar, eggs and very ripe bananas, to /output/entry.txt.

No external dependencies, no network, no secrets.
"""

import os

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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
