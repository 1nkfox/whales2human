# Plan: the first ADEON season, 2017-2018

Frozen on 2026-12-22, before any sound of that season was read. Owner @abarsegov. Agent-written.

## Question

At depth, hunting sperm whales near one lander share a [course](../../discoveries/shared-course.md) and a [depth](../../discoveries/shared-depth.md).
Do neighbours still tell where a whale moves next once we know the course and the depth the group **already had**? If not, everybody simply keeps going, and
a neighbour is only a copy of the past. The four recorders set aside for this question in 2019-2020 heard too few whales to answer it.

## Data

Six recorders of the first season, four hydrophones each: BLE AMAR501 and AMAR508, SAV AMAR510 and AMAR505, WIL AMAR511 and AMAR379
([source](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)). BLE AMAR508, SAV AMAR505 and WIL AMAR379 recorded 43 of every 60 minutes (two files of 19 min and one of 5). *Corrected before any scoring, the first version said 58.*

- **Seen so far:** file names, sizes and stream headers. No sound, click, bearing or whale.
- **Another year.** Nothing overlaps the 2018-2020 recordings used before. The same whales may return, as in every season.
- **Left out:** days of a change of recorder (first day of AMAR508, AMAR505 and AMAR379). The last two days before the 2018-2019 recorders began.
  HAT, JAX, CHB and VAC, which are shallow and gave no usable whales in 2019-2020.
- A recorder enters if at least 90% of loud clicks lie on one ellipsoid, the echo delay error is below 40 ms and the two independent estimates of the
  vertical agree within 15 degrees. The last condition is new. CHB passed without it in 2019-2020 although its two verticals were 90 degrees apart.

## What 8 kHz changes

These recorders kept only sound below 4 kHz. I thinned 667 recordings of BLE AMAR384 (2018-2019, already used) to 8 kHz and chose the settings there:
band 1.4-3.7 kHz, wider angular tolerances, **speeds over 60 s instead of 30 s**. Against the full recordings about 60% of the pairs remain, and speeds correlate at about 0.65.

| Score on the thinned recordings | 16 kHz | 8 kHz |
| --- | --- | --- |
| common velocity | +0.156 | +0.211 (0.076 to 0.398) |
| depth of two whales in the same minute | +0.376 | +0.359 (0.234 to 0.530) |
| side by side | -0.255 | **+0.028** (-0.208 to 0.219), lost |

The 16 kHz column also holds SAV and WIL. The rank is lost because it needs positions. **I will not claim anything about side-by-side swimming from this season.** The
script still prints it.

## Tests ([`season.py`](season.py))

"Older" means everything heard at the site more than 4 min (course) or 2 min (depth) and up to 1.5 h before the forecast, the whale itself included. Only the past is
used. A partial correlation is taken over all forecasts. Its interval resamples station-days.

| | Forecast | Given | Added | Prediction |
| --- | --- | --- | --- | --- |
| **A** | sideways speed of B, next 2 min | B's last minute, B's last 4 min, older course | course of neighbours, last 4 min | above 0 |
| **B** | vertical speed of B, next 2 min | B's rate, earlier rate, depth (three terms), older depth | neighbours' depth relative to B | above 0 |
| C | common velocity and shared depth | | | above 0, a replication |

- **A and B are judged separately.** Each fails if its 95% interval includes 0. Fewer than 300 forecasts or 10 station-days is no verdict.
- **Control:** neighbours from other days (`--decoy`) must give an interval that includes 0 in A. Otherwise A is void.
- A single station-day must not carry the result. The score without the largest day is reported and must keep its sign.

## What I already know, and the odds

| | 2018-2019 | 2019-2020 | 2018-2019 thinned to 8 kHz |
| --- | --- | --- | --- |
| A | +0.153 (0.012 to 0.299), 424 forecasts | +0.060 (-0.021 to 0.174), 435 | +0.099 (-0.022 to 0.247), 255 |
| B | +0.042 (-0.047 to 0.105), 618 | +0.116 (0.044 to 0.212), 648 | +0.075 (-0.023 to 0.156), 357 |

Both effects are small if they exist. With 1,000 forecasts I expect a standard error near 0.04, so a true value of 0.08 is found about half of the time. **A
failure will therefore not show that neighbours are useless.** I will report the interval and what size of effect it excludes.

## What a success would not show

A neighbour that reaches a patch or a current first would also help the forecast. No result here shows that a whale listens to another.

## Changes before scoring

- **2026-12-22, 11:40 UTC.** `scan.py` built the trains with the 16 kHz tolerances, not with the wider ones chosen above. Noticed in the printed calibration of the first
  recorder (AMAR508), before any score. Fixed, trains built again. No course, depth or pair had been looked at.
