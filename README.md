# The Fridge at 3 A.M. — Caught Mid-Disco

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/WaterRainCat/fridge-at-3am/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/WaterRainCat/fridge-at-3am/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

One image, one joke: you opened the fridge at 3 a.m. and caught the food
mid-disco. A cheese wedge DJs behind cracker turntables, a pickle and an egg
freeze mid-dance under the disco ball, string lights sag under the top shelf,
the clock says 3:00, and every single one of them is staring straight at you.

`main.py` (Python 3.13, standard library only — no PIL) draws the scene with
flat vector-style shapes at 2x supersampling, downsamples to 1024x1024, and
writes one PNG to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`),
atomically and deterministically.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
