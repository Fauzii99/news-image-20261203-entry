# Thursday 3 December 2026: the world in one page

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Fauzii99/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Fauzii99/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page that sums up Thursday 3 December 2026 in one image:
**35 verified stories across 7 regions** — the giant date masthead names the
day; three big illustrated heroes (the Russian drone strike on the Obolon mall
in Kyiv, 4 killed and 26 wounded; November breaching 2°C for the first time,
Copernicus +2.05°C; the Lok Sabha passing the bill that takes India's lower
house from 550 to 850 seats with a 33% women's quota) lead ten more
illustrated tiles and a 22-item numbered index, with a six-figure numbers
strip, a region-counts bar, a UTC timeline strip, a numbered world map, and a
DATE CHECK box that names other days' news deliberately left out (Buffett died
1 Dec; Caine died 1 Dec; the Kyiv embassy blast 2 Dec; Estonia's shutdown
30 Nov; the Alaska and Mexico quakes 30 Nov; the MLB lockout 1 Dec).
Every main story carries its source and a certainty badge (CONFIRMED /
OFFICIAL / REPORTED / CLAIM), and each hero carries a one-line
WHY IT MATTERS. Press time 24:00 UTC.

## How it is built

`render.py` draws the 1024×1024 page with Pillow (fixed fonts, no
randomness, no network, no clock). `main.ts` copies the bundled `entry.png`
to `/output/entry.png`, so both runs write byte-identical output
(verified: two cold runs, identical sha256). The palette render
(106,439 bytes) is the entry image; the RGB render is kept in the work
directory only.

## What the page covers

The sheet is organised by region, seven of them, with the count of items
per region printed in a bar near the top so the spread is visible at a
glance: Climate 2, Europe 7, Middle East 5, Americas 7, Asia-Pacific 8,
Africa 3, Sport & Space 3. The ten tiles are Kim ending his first China
visit in 15 years; 224 feared dead off Mauritania; Nepal declaring 3,915
flood missing dead; Huang admitting AI chips reach China; a storm flooding
20,000 Gaza tents; Houthi debris hitting a Riyadh tower; a mine blast on
a Hormuz tanker; the M5.3 Mackay quake; the Europa Clipper flyby at
20:14 UTC; and the EU tightening visas for Russians.
