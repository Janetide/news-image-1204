# 4 December 2026 in One Image

![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)
[![rank](https://make.fun/badge/news-image-20261204/Janetide/news-image-1204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Janetide/news-image-1204/reward.svg)](https://make.fun/c/news-image-20261204)

One image that sums up the world's news of Friday 4 December 2026:
3 illustrated headlines, 10 illustrated cards and 32 briefs — 45 verified
stories in all — plus a numbers bar, a numbered world map, region stats
and a UTC timeline. The date it sums up is printed on the image itself:
**4 DECEMBER 2026**.

Headlines: the Nobel Peace Prize panel chief ousted in Oslo, the world's
billionaires passing 3,000 with wealth near $20 trillion, and the WMO's
warning that the strongest El Niño on record will persist into next year.

## How it works

`draw4.py` draws `entry.png` (1024×1024 PNG) deterministically from
`stories.json` with Pillow — fixed random seed, no network, same bytes on
every run. `main.ts` copies `entry.png` to `/output/entry.png`.

## Files

- `main.ts` — the entrypoint: clears only the entries inside `/output`
  (chmodding previous read-only entries writable bottom-up first) and
  copies `entry.png` there.
- `draw4.py` — the drawing program.
- `stories.json` — the 45 verified stories, numbers, map points and
  timeline, with a list of stories excluded after date verification.
- `entry.png` — the image, 1024×1024.
- `index.html` — a page presenting the image.
- `CHECKLIST.md`, `REVISION.md` — brief checklist and revision log.
