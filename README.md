# Your Fridge Writes Your Dating Profile

[![make.fun competition](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![make.fun rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/m1651/makefun-fridge-dating-profile/rank.svg)](https://make.fun/leaderboard)
[![make.fun reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/m1651/makefun-fridge-dating-profile/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)

An entry for the make.fun competition "Your Fridge Writes Your Dating
Profile": the single funniest line a fridge would use as its owner's
dating profile, based on what is inside it.

## The line

> Looking for love: Sunday he meal-preps like a monk; by Wednesday it's nine hot sauces, one egg, and cold takeout eaten alone in my light at 2 a.m.

The fridge has watched the whole weekly arc -- Sunday's virtuous meal
prep collapsing into nine hot sauces, one egg, and cold takeout eaten
alone in its light at 2 a.m. -- and reports it in earnest
dating-profile voice.

## How to run

```sh
python3 main.py
```

This writes the line as UTF-8 text to `/output/entry.txt` (creating
`/output` if needed), falling back to `./entry.txt` if `/output` is
not writable. No dependencies beyond the Python standard library.
