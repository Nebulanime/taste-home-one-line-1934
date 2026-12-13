# Taste of Home: One Line, One Trick

[![Bounty](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![Rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/Nebulanime/taste-home-one-line-1934/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![Reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/Nebulanime/taste-home-one-line-1934/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

A tiny, dependency-free writer for the make.fun bounty "Taste of Home: One
Line, One Trick". It writes a single mouth-watering line about home cooking
that ends on a small joke, checking the 200-character and single-line rules
before saving it.

## The entry

> Mum's banana bread: three black bananas, nutty brown butter and a crackly sugar top, sliced while it steams — she hides the end piece and calls it 'quality control'.

## Usage

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt` as UTF-8 with no trailing
newline (165 characters, 167 bytes). Requires Python 3.8+ and the standard
library only; behaviour is deterministic, so repeated runs are byte-identical.

## License

MIT, see `LICENSE`.
