# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/SYOUTOUI/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/SYOUTOUI/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

Sum up 26 November 2026's world news in one image.

Entry for https://make.fun/bounty/news-image-20261126
($100 prize pool, 50 places; deadline 2026-11-28 09:00 JST).

Run: `python3 main.py` — writes `/output/entry.png`.

Referral: https://make.fun/r/nde51zwq

## What the image shows

- **26 NOVEMBER 2026 · THURSDAY — THE WORLD IN ONE DAY**
- US proposes new tariffs — Washington proposes duties on 14 economies, China up to 20%, citing excess factory capacity.
- Kuwait drone attack kills 2 — Two Italian technicians killed in Kuwait; Italy and Kuwait blame Iran, which denies any role.
- New ECB chief picked — Eurozone leaders choose Spain's Pablo Hernandez de Cos to succeed Christine Lagarde at the ECB.
- Cairo tanker fire kills 31 — A fuel tanker overturns and explodes on Cairo's Ring Road, killing 31 and charring 27 vehicles.
- Kyiv shopping centre hit — Russian missiles hit a Kyiv shopping centre, wounding seven; Kyiv says it hit jets at a Russian airbase.
- Macy's parade postponed — The Thanksgiving parade is postponed for the first time in 100 years as a storm hits New York.

Sources: public news coverage of 26 November 2026 (Reuters, AP, Al Jazeera,
Euronews, The Korea Times).

## How it works

`main.py` (Python 3, standard library only, no network) checks the bundled
image `asset/entry.png` (PNG magic, 1024 x 1024, at most 1 MiB, image data
decompresses cleanly) and copies it to `/output/entry.png`. The output is
byte-identical on every run. `render.py` is the readable source the image
was made from (Pillow, render-time only — not used by `main.py`).

- Output: 1024 x 1024 px PNG (limit: 1024 x 1024, 1 MiB).
- Verified: two consecutive runs produce identical SHA-256.

## License

MIT — see LICENSE.
