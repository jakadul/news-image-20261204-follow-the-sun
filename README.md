# Friday 4 December 2026, following the sun

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jakadul/news-image-20261204-follow-the-sun/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jakadul/news-image-20261204-follow-the-sun/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One 1024×1024 image of the world's news on **Friday 4 December 2026**: 44 dated stories across 13 regions and 32 fields. Three lead panels (Seoul, Mumbai, Washington) carry a "why it matters" line; ten smaller panels follow the day east to west, from Sydney's heatwave to Bolton's sentencing in Maryland. Every panel has a drawn scene, one number, its sources and a status badge (OFFICIAL or CONFIRMED). A strip gives Friday by the clock in UTC (fixed release and publication times), a map in the masthead draws the sun's path through the 13 pins, 31 sourced briefs run underneath, and a date-check strip names the earlier stories that were left out.

![entry](entry.png)

## Panels

| # | Story | Sources | Badge |
|---|-------|---------|-------|
| 1 | Court trims ex-president Yoon's treason term: Seoul High Court upholds his conviction for sending drones over Pyongyang before his 2024 martial law. | AFP · AL JAZEERA · SBS | OFFICIAL |
| 2 | India's central bank raises rates by half a point: The RBI lifts its repo rate from 5.50% to 6.00% as inflation breaks its 6% ceiling. | RBI · BUSINESS STANDARD | OFFICIAL |
| 3 | US employers cut 6,000 jobs in November: Friday's 8:30 am report missed forecasts of a gain; the jobless rate dips to 4.0%. | BLS · CNBC | OFFICIAL |
| 4 | Heatwave grips Sydney: Western suburbs pass 40°C; total fire bans. | BOM · AFP | CONFIRMED |
| 5 | Papua riot toll rises to 62: Police count 69 hurt in Jayapura and Paniai. | AL JAZEERA · POLICE | CONFIRMED |
| 6 | VP Sara Duterte testifies at her trial: Defends her assets in the Senate court; 2,000 police outside. | REUTERS · GMA | CONFIRMED |
| 7 | US F-16 downed near Hormuz: Pilot ejects off Oman and is rescued by a drone boat. | CBS · WSJ · CENTCOM | CONFIRMED |
| 8 | Hezbollah backers declare a 'day of rage': After 3 days of Beirut clashes over 13 charged over explosives. | AL JAZEERA · DN | CONFIRMED |
| 9 | Storms flood Gaza tent camps: UN chief urges Israel and Hamas to clear aid routes. | AL JAZEERA · UN | CONFIRMED |
| 10 | UN chief pleads for Sudan aid: Acute hunger hits 19m; a $2.8bn gap in funding. | UN · ALLAFRICA | OFFICIAL |
| 11 | Kyiv holds a day of mourning: For 13 killed in Russian strikes on 2–3 Dec; flags lowered. | KYIV CITY · LB.UA | CONFIRMED |
| 12 | Mercosur summit ends in a rift: Milei takes the chair; Lula says Brazil will deal alone. | BA TIMES · INFOBAE | CONFIRMED |
| 13 | Bolton sentenced over classified notes: Ex-security adviser also fined $2.25m; US sought 5 years. | NPR · CNBC | OFFICIAL |

## Friday by the clock (UTC)

- **13:30** US jobs report (8:30 ET)
- **21:00** Wall St close: Nasdaq 100 −2.6%
- **23:19** CBS: US F-16 lost near Hormuz

## Briefs

- **KAMCHATKA** Shiveluch ash 10 km high (TIMES NOW)
- **MARKETS** Kospi −5%, Nikkei −2.7% (WSJ)
- **HONG KONG** Life terms in model murder (AFP)
- **MYANMAR** Monks march on ICJ ruling (AJ)
- **BANGLADESH** Rebel ambush kills 4 troops (PROTHOM ALO)
- **UZBEKISTAN** Leader's daughter heads party (RFI)
- **IRAQ** Thousands rally for Sadr reforms (AJ)
- **ISRAEL** Eisenkot eyes a coalition (AJ)
- **GAZA** US plans a 500-troop foreign force (DN)
- **GAZA** Hospitals: 5–6 days of care left (DN)
- **ETHIOPIA** MPs back Abiy presidency (ALLAFRICA)
- **SUDAN** UAE quits peace Quad (ALLAFRICA)
- **DR CONGO** Talks ease Uganda row (ALLAFRICA)
- **BOTSWANA** 41 elephants found dead (ALLAFRICA)
- **CAPE TOWN** Fire razes ~100 homes (ALLAFRICA)
- **GHANA** Summit on aid self-reliance (ALLAFRICA)
- **GAMBIA** Barrow eyes 3rd term in vote (RIO TIMES)
- **RUSSIA** Sarov nuclear centre blast: 5 dead (NBC)
- **UKRAINE** Hourly power cuts (UKRENERGO)
- **RUSSIA** UK, French envoys summoned (AA)
- **SWITZERLAND** OSCE ends with no 2027 chair (OSCE)
- **AUSTRIA** Draft to rise to 9 months (REUTERS)
- **FRANCE** Climate author Malm detained (DN)
- **CUBA** Leaflet plane over Havana (AP)
- **EL SALVADOR** 564 gang suspects on trial (AJ)
- **MEXICO** Nayarit: 31 cars burned (RIO TIMES)
- **US** ICE held 800+ pregnant women (GUARDIAN)
- **US** Judge: Kennedy Center can close (AJ)
- **US** Trump hedges on Epstein bill (AJ)
- **CHESS** Sindarov leads Gukesh 5½–3½ (FIDE)
- **CRICKET** Pretorius, 20: tons in all formats (AFP)

## Left out (not Friday's news)

Buffett's death (Tue 1) · Huang's Congress grilling (Thu 3) · Keystone XL revived (Thu 3) · Hormuz tanker mine (Thu 3)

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
