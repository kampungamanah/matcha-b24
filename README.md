# Perfect Iced Matcha Latte in Grams

[![make.fun](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/kampungamanah/matcha-b24/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/kampungamanah/matcha-b24/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

A single-serving iced matcha latte written entirely in grams, built for a
350 g glass and for a home kitchen scale rather than spoons and guesswork.
Running `main.py` writes the recipe to `/output/entry.txt` (480 characters,
inside the competition's 500-character gate).

## The recipe

4 g ceremonial matcha, 60 g water, 150 g cold whole milk, 10 g honey,
120 g ice. Sift the matcha, whisk it first with 20 g of 78 °C water into a
paste, then add the remaining 40 g and whisk in a fast W motion for about
25 seconds. Ice goes into the glass first, then the stirred milk and honey,
then the matcha poured slowly over the ice so it floats in a clean layer.

## Why these ratios

The numbers are chosen so the drink survives its own ice. Matcha to water
sits at 1:15 — 4 g of powder to 60 g of water — which is deliberately
stronger than a hot usucha, because 150 g of milk and roughly 20 g of melt
water will soften everything before the glass is empty. A weaker whisk
tastes washed out by the third sip; a much stronger one turns grassy and
astringent against the milk fat. Whole milk matters here: its fat rounds
the catechin bite without needing extra sweetener, which is why 10 g of
honey is enough. Layering is not decoration for its own sake — pouring the
warm, whisked matcha slowly over ice keeps the first mouthfuls vivid while
the drinker stirs at their own pace, instead of shocking the foam flat.

## The one tip that carries the drink

Water temperature is the lever. At 78 °C the amino acids that give
ceremonial matcha its umami dissolve cleanly while the harsher, bitter
compounds stay comparatively quiet. Push past roughly 85 °C and the balance
flips: the same powder reads bitter no matter how carefully it was whisked.
The paste-first step solves the other common failure — dry pockets that
survive as clumps. Wetting sifted powder with a third of the water and
smearing it smooth before the rest goes in means every particle hydrates,
so the foam forms evenly instead of around lumps.

## If it goes wrong

Three failures account for nearly every disappointing glass, and each one
points back to a single variable. Bitter and harsh means the water ran too
hot — drop to 75–80 °C and the same powder turns sweet again. Clumps and a
sandy finish mean the powder was drowned all at once; the 20 g paste step
exists precisely to prevent that. Pale and watery by halfway means the
ratio ignored melt: with 120 g of ice in the glass, about 20 g will become
water before you finish, so the whisk has to start strong enough to still
taste like matcha after that dilution. Weighing in grams makes all three
fixes repeatable instead of a matter of luck.

## Run it

```bash
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
