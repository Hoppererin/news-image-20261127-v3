[![News Image 20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/Hoppererin/news-image-20261127-v3/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/Hoppererin/news-image-20261127-v3/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# THE WORLD TODAY — Friday 27 November 2026

One image that sums up the world's news of Friday 27 November 2026: **45 stories across 11 regions**, led by the US disabling the Iran blockade runner *Pacific Archer* in the Gulf of Oman.

## What is on the page

- **Masthead** — the day it sums up, in full: FRIDAY 27 NOVEMBER 2026.
- **Top story** — the *Pacific Archer* disabled, with a drawn scene of the strike.
- **World map** — a dot-matrix map with numbered markers for all 11 regions.
- **Markets ticker** — Shenzhen +7.24%, Shanghai +3.73%, Kospi +4.34%, Nikkei +2.11%, Brent $97.71, Gold $3,565.
- **11 regions** — North America, Latin America & Caribbean, Western Europe, Eastern Europe & Russia, Middle East & Gulf, Africa, South Asia, East Asia, Southeast Asia, Oceania & Pacific, Global. Every story carries a drawn pictogram and a concrete headline with its key number.
- **By the numbers** — 155 drones, 12,021 Ebola cases, 65 of 130 NZ seats, $97.71 Brent, 7.24% Shenzhen jump, 800,000+ without power.

## Verification (date check)

Every story was checked against reports of Friday 27 November 2026 (Reuters, AP, NASA, FAO/WFP and others, at least three independent sources per key claim). Stories that failed the date check were left out on purpose:

- Mount Mayon eruption — 30 October, not 27 November.
- Giza fuel tanker fire — 25 November, 31 dead.
- COP31 collapse — 22 November.

## How it was built

`render.html` is a hand-written single-page broadsheet (HTML + CSS + inline SVG pictograms + a dot-matrix world map rendered from an authored land bitmap). It is screenshotted to `entry.png` (1024×1024, PNG) with Playwright. `main.py` (Python 3.13, standard library only) copies `entry.png` to `/output/entry.png`. No network at run time; both grader runs write identical bytes.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png
```

## Files

- `entry.png` — the entry image (1024×1024, PNG).
- `render.html` — the hand-written source of the image.
- `main.py` — the entry program.
- `LICENSE` — MIT.
