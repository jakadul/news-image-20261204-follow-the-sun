# Friday 4 December 2026, following the sun

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jakadul/news-image-20261204-follow-the-sun/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jakadul/news-image-20261204-follow-the-sun/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One 1024×1024 image of the world's news on **Friday 4 December 2026**, told east to west in the order the day
reached each place: Sydney's heatwave first, then Papua, Seoul, Manila, Mumbai, Hormuz, Gaza, Kyiv, Lugano,
Banjul and Montevideo, and Washington last. A world map draws the sun's path through the 14 numbered stories. Each
story gets a panel with a drawn scene, a single number, a "why it matters" line, its sources and a status
badge. 21 shorter items run underneath, and a date-check strip names the earlier stories that were left out.

![entry](entry.png)

## Stories

| # | Story | Sources | Badge |
|---|-------|---------|-------|
| 1 | Sydney passes 40°C in its first big heatwave; total fire bans | BoM, NSW RFS, AFP | CONFIRMED |
| 2 | Papua riot toll rises to 62 dead, 69 hurt | Al Jazeera, Indonesian police | CONFIRMED |
| 3 | Kospi −5%, Nikkei −2.7% after a WSJ report on OpenAI revenue | Korea Times, WSJ | REPORTED |
| 4 | Seoul High Court cuts Yoon Suk Yeol's drone-case term from 30 to 23 years | AFP, Al Jazeera, SBS | OFFICIAL |
| 5 | VP Sara Duterte testifies at her Senate impeachment trial | Reuters, Rappler, GMA | CONFIRMED |
| 6 | RBI raises the repo rate by 0.5 point to 6.00% | RBI, Business Standard | OFFICIAL |
| 7 | US F-16 shot down over the Strait of Hormuz; pilot rescued | CBS | REPORTED |
| 8 | Gaza displacement camps declared disaster zones as storms hit | Al Jazeera, UN | REPORTED |
| 9 | Kyiv's day of mourning after Russia's strike on a shopping centre | Kyiv city administration, AP | CONFIRMED |
| 10 | OSCE ministerial in Lugano ends with no chair agreed for 2027 | Kyiv Post, OSCE | CONFIRMED |
| 11 | Gambia's campaign closes before Saturday's election | Reuters, ACSS | CONFIRMED |
| 12 | Mercosur summit in Montevideo ends in a Milei–Lula clash | BA Times, Infobae | CONFIRMED |
| 13 | US payrolls fall by 6,000 in November; unemployment 4.0% | BLS, CNBC | OFFICIAL |
| 14 | John Bolton sentenced to six months and fined $2.25m | NPR, CNBC, Politico | OFFICIAL |

The map uses [Natural Earth](https://www.naturalearthdata.com/) 1:110m land (public domain), in `data/`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` checks the committed `entry.png` and copies it to the output folder. To draw it again
(Python 3, Playwright with Chromium):

```sh
python3 tools/render.py entry.png
```

- `src/stories.py`: every story, number, source and badge
- `src/scenes.py`: the drawn scene for each panel
- `src/worldmap.py`: the map, its pins and the sun's path
- `src/build.py`, `src/style.css`: the page
- `tools/render.py`: renders at 1024×1024 and reports any text that overflows

MIT licence.

---

<sub>Entered on [make.fun](https://make.fun/?ref=nf3jcsds&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
