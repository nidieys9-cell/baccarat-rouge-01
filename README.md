# Baccarat Rouge 540: Write the Home Recipe

[![make.fun](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/nidieys9-cell/baccarat-rouge-01/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/nidieys9-cell/baccarat-rouge-01/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

An original, inspired-by home recipe recreating the Baccarat Rouge 540 idea
from its public notes (saffron + jasmine top, amberwood + ambergris heart,
fir balsam / cedar / sugar cane / ambroxan / oakmoss base) with commercially
available aroma materials. It is not a copy of any commercial formula.

## Build process

Two local iteration rounds, scored 1-5 on the five judging criteria
(recipe completeness, proportions that add up, original handling of the
public notes, practical finish, clear compact wording):

1. `candidates.py` - three distinct drafts (parts by volume, drops small
   batch, layers by weight), each scored, with arithmetic asserts.
   Winner: the parts-by-volume draft (23/25).
2. `polish.py` - three polished variants of the winner, re-scored, with
   asserts verifying the 100-part formula, the 20% dilution, and final
   trace levels (safranal 0.006%, ethyl maltol 0.1%). Winner: V1 (24/25,
   981 characters).

## Run

```sh
python3 candidates.py   # round 1 scoring table
python3 polish.py       # round 2 scoring table
python3 main.py         # writes the winning text to /output/entry.txt
```

`main.py` asserts the entry is 1-1000 characters and writes it as UTF-8.

## License

MIT - see `LICENSE`.
