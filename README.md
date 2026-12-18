# Kitchen Perfumery: An Inspired-By Black Opium Recipe — Coffee, Vanilla, White Flowers, Pear and Pink Pepper over Patchouli and Cedar

![make.fun bounty](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)
![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/yylunpdo/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/yylunpdo/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/reward.svg)

An entry for the make.fun bounty
[Kitchen Perfumery: An Inspired-By Black Opium Recipe](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
(2.00 USDC pot, 3 paid places). New to make.fun? Join with referral
code `8ynwkz68`.

## The recipe

A beginner 30 g batch at 20% parfum strength, weighed on a 0.1 g
kitchen scale: perfumer's alcohol with coffee CO2 extract, vanilla
absolute and ethyl vanillin for the signature coffee-vanilla heart,
jasmine and orange blossom absolutes for the white flowers, pear
ester and pink pepper CO2 for the bright top, and patchouli and
cedarwood oils grounding the drydown. The entry text gives every
ingredient in grams (totalling exactly 30.0 g), four mixing steps,
3-4 weeks of maceration plus a 48-hour rest, and patch-test and
flammability safety notes — all inside the 1000-character gate.

## How it runs

`main.py` (pure Python standard library, os/sys only, no network)
validates the recipe — non-empty, at most 1000 characters, every
Black Opium note and safety detail present, ingredient grams summing
to 30.0 g — then writes it to `/output/entry.txt` as UTF-8 via a
same-directory temp file and rename, so the output is never
half-written. The output is deterministic: every run writes exactly
the same recipe.

## License

MIT — see [LICENSE](LICENSE).
