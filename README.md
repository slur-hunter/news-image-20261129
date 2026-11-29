# The World in One Day — 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/slur-hunter/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/slur-hunter/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

A newspaper front page that sums up the world's news of **Sunday 29 November 2026** in one image.

- **37 dated, sourced stories** across **11 regions**: 13 full stories, each with a drawn illustration, a dateline, a confidence tag (OFFICIAL / CONFIRMED / REPORTED / CLAIM), a headline, a body, a WHY IT MATTERS line and a named source — plus 24 more one-line stories in ALSO ON.
- **Numbers strip** (7 big numbers, every one taken from a story on the page), **region pills**, **a timeline** of seven moments in local times, and a **world map** with 13 numbered pins (minimum pin separation 26 px, verified in code) and dots for the other stories.
- **Date check box**: what was left out on purpose (Thanksgiving 26 Nov, the Macy's parade moved to 28 Nov, the Davis Cup semi-finals 28 Nov, Taiwan voting 28 Nov, Victoria voting 28 Nov).
- **Confidence legend** and a footer stating that every story happened or was first reported on 29 November 2026, with no speculation shown as fact.

## How it is built

`draw.py` (Python 3, Pillow, no network) draws `entry.png` (1024×1024, under 1 MiB) deterministically — two runs produce byte-identical output. `main.ts` (Node 22, standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

See `dossier.md` for the full story list with sources.
