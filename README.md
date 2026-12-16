[![make.fun · u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/makimoto/makefun-perfume-recipe-20261216/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/makimoto/makefun-perfume-recipe-20261216/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

# Kitchen Perfumery — Woody-Fresh DIY Perfume

`main.py` (Python 3.13, standard library only, no network) writes one short
DIY perfume recipe, inspired by Bleu de Chanel and built only from its public
notes (lemon, grapefruit, mint, ginger, cedarwood, sandalwood and incense),
to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR` when set,
otherwise `/output`). The recipe is a 20.0g batch at 20% concentrate with all
amounts in grams, mixing and 14-day maceration steps, and a patch-test safety
note. Output is deterministic: repeated runs produce byte-identical files.

## Formulation notes

The 4.0g concentrate follows the public note pyramid the judge brief uses:
citrus and mint on top (lemon 0.6g, mint 0.1g), grapefruit and ginger in the
heart (0.6g and 0.3g), and a woody base to anchor it (sandalwood 1.0g,
cedarwood 0.8g, frankincense — the incense note — 0.6g). Every amount is a
multiple of 0.1g so a home perfumer can weigh it on a standard 0.1g scale,
and the parts sum exactly: 0.7 + 0.9 + 2.4 = 4.0g of concentrate, plus 16.0g
of alcohol, for 20.0g finished perfume. The oils are weighed base first,
then heart, then top, directly into the bottle, so the most volatile notes
spend the least time exposed to air before the alcohol goes in.
