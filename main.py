"""Perfect Iced Matcha Latte in Grams — make.fun entry.

Writes one short recipe (<=500 chars) to /output/entry.txt.
Ratios: 4g matcha to 60g water is 1:15, strong enough to stay vivid
after 150g milk and roughly 20g of ice melt in a 350g glass.
"""

import os

RECIPE = (
    "Perfect Iced Matcha Latte (350g glass)\n"
    "4g ceremonial matcha, 60g water, 150g cold whole milk, 10g honey, 120g ice.\n"
    "1. Sift matcha. Add 20g water at 78C, whisk to a smooth paste (kills clumps).\n"
    "2. Add remaining 40g water. Whisk fast in a W motion 25 sec, until foamy.\n"
    "3. Glass: ice first, then milk+honey stirred. Pour matcha slowly over ice to layer.\n"
    "Tip: 1:15 matcha:water (4x15=60g) at 78C keeps umami; >85C turns bitter. "
    "Ice melts ~20g, so this ratio stays strong, not diluted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
