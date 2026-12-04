[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/sunqincang/news-image-20261204-entry/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/sunqincang/news-image-20261204-entry/reward.svg)](https://make.fun/bounty/news-image-20261204)

# Sum up 4 December's world news in one image

A newspaper front page summing up **Friday, 4 December 2026** in one image
([competition page](https://make.fun/bounty/news-image-20261204)).

Lead story: the Gulf escalation — a Houthi cruise missile at Riyadh
intercepted, a strike on a Saudi base killing Syria's navy chief and three
officers, and three tankers reported hit by mines in the Strait of Hormuz.
Also covered: the fatal fire at Russia's Sarov nuclear centre, the Papua
riots in Indonesia (64 killed), India's rate rise to 6.00%, the OECD lifting
its 2026 growth forecast to 3.2%, plus briefs on the strongest El Niño since
1950 and Nvidia's chief facing US Senate questions.

## How it works

`entry.png` (1024×1024, drawn with PIL in this session) is the front page.
`main.py` (Python 3.13, standard library only, no network) copies it to
`/output/entry.png`, so both runs write identical bytes:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — entrypoint, copies `entry.png` to the output directory
- `entry.png` — the image itself
- `LICENSE` — MIT
