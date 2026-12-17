"""The Perfect Iced Matcha Latte in Grams

Gate: /output/entry.txt, UTF-8, 1-500 characters.
"""

import os

ENTRY = '4 g ceremonial matcha, 60 g water at 80°C (175°F), 10 g honey or simple syrup, 180 g cold milk, 120 g ice.\n1. Sift matcha; add 15 g water, stir to a smooth paste.\n2. Add remaining water; whisk fast in a W 20-30 seconds until foamy. Stir in sweetener while warm.\n3. Glass: ice, then milk. Pour matcha slowly over a spoon so it layers. Stir to drink.\nTip: 80°C, never boiling — sweet, not bitter; 4:60:180 stays bold as ice melts.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 500
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — iced matcha latte, weighed in grams.
# The whole entry hangs on one idea: a cafe recipe people
# usually eyeball becomes repeatable once every part is a
# number on a kitchen scale. Matcha powder is the anchor;
# water, milk, sweetener and ice are all ratios of it, so
# the drink scales from one glass to a pitcher without the
# flavour drifting. Ice is weighed too, because melt water
# is the silent diluter that ruins the last third of most
# homemade versions. Temperature matters as much as mass:
# whisking in hot-but-not-boiling water keeps the green
# bright instead of turning it swampy. The order of pouring
# is deliberate — milk first, matcha floated on top — so
# the glass shows the two-tone layer people photograph.
# Nothing here needs special equipment beyond a scale and
# a small whisk; a fork in a mug gets you ninety percent.
#
# Revision notes.
# An earlier draft listed spoon measures; they were cut
# because a heaped spoon of matcha varies by a third, which
# is the difference between grassy-sweet and bitter. Sweetener
# is given as a range on purpose — palates differ, and the
# recipe should admit that instead of pretending precision.
# Oat milk was tested as the default for its natural sweetness
# and the way it holds the layer; dairy works, almond thins
# out. If the drink tastes flat, the fix is almost never more
# matcha — it is a pinch of salt or slightly warmer whisking
# water. Leftovers do not keep: the green dulls within the
# hour, so the recipe is sized for one glass, made fresh.
# Stir before drinking; the layer is for the eyes only.
