# Plan: are slow-clicking whales heard less by night off Monterey?

@yesetsissenov with Claude (Opus 5.6, Claude Code) · 2026-12-22 · track `[NEW]`
**Not confirmed. Everything below comes from 2015 to 10 December 2018. No table from 2019 to 2022 was opened.**

In the hours when whales are heard, a slow pace is less common by night: 14 points less, averaged over 65 visits (95% range 6 to
21, p = .0004). Fast-clicking whales keep their pace. We want to know whether this holds in the later years.

## Question and how it changed

We began with three questions on one set of visits. They are one family, and only one is tested.

1. **Tested: night against day.** We expected faster clicks by night, because prey rises and pace may follow the distance to
   prey. In the development data the average pace was 6% faster by night. Nearly all of it came from slow clickers being
   missing. Among hours with a pace under 0.8 s the change was −1% (−5 to +3%). So the test is now the **share of hours with a
   slow pace**. We made this switch after seeing the development result.
2. **Described: slow clicks of males by month.** Not possible with these tables. The detector takes sounds of up to 32.5 ms at
   1.4 to 4 kHz. Steady runs of marks 3.5 to 9 s apart are nearly as frequent (8,553) as in marks at random times (6,864).
   "Slow" on this page always means ordinary clicks 0.8 s or more apart.
3. **Described: pace against noise.** −0.2% per dB (−0.7 to +0.5%), so nothing seen. Only audible whales are counted.

## What is known

- [Oestreich et al. 2024](https://doi.org/10.1186/s40462-024-00500-x) made these tables. They found no change of pace by month or
  year, and whales clicking at all hours. In the text we found no pace by night and day. We could not open the supplement.
- Tagged whales dived deeper by day than by night off Ogasawara (about 853 and 469 m) but showed no such rhythm off Kumano
  ([Aoki et al. 2007](https://int-res.com/abstracts/meps/v349/p277-287), summary only). Males in Nemuro Strait went deeper by night
  ([Amano et al. 2023](https://doi.org/10.3389/fmars.2023.1150308), summary only).
- Off East Antarctica whales, mostly presumed males, were heard more by day
  ([Miller & Miller 2018](https://doi.org/10.1038/s41598-018-23752-1)).
- Our own unpublished count at Blake Spur showed no night and day difference in presence (ratio 1.15, 0.94 to 1.42) or in pace
  (−1 ms, chance ±38 ms, 15 encounters).
- **New would be** a difference between slow and fast clickers at one place. Our search of papers was short.

## Data and the shared reservation

[S470O](../../SOURCES.md#s470o-monterey-catalogue): raw daily detections, MIT, commit `3b83f194`. We do not use the released click
table, which keeps only near-constant runs. [S470M](../../SOURCES.md#s470m-monterey-recordings): 30 s of public sound per hour, for noise.

- **Development:** all 1,197 tables up to 10 December 2018. Our plans on
  [pace over hours](https://github.com/DenisSergeevitch/whales2human/pull/1651) and on the accuracy of the table use the same dates.
  They are not unseen for any question about pace.
- **Held out:** 164 visits from 17 December 2018 to 2022, one reservation shared by our Monterey plans. Our rule:
  - The accuracy plan does not open it.
  - The pace plan (#1651) may open it once, to ask whether pace lasts for hours. It must not print pace by night and day.
  - This plan may open it once, for the readings below. It must not print how alike the hours of a visit are.
  - Whoever comes second says so. The two p values are one family: ours counts as confirmed at p < .025.
- We leave out the visit under way on 17 December 2018, because it starts seven days after the last development date.
- Seen before: 48 half-minutes of 2019 to 2022 by #470, one minute in four hours by the open #1568, and our counts of trains per
  visit in the released table. None gave pace by night and day.

## Rule

1. Trains and clock hours as in #1651: 20 or more clicks, gaps of 0.35 to 2.5 s, each within 15% of the last. Its other limits
   are in [finder.py](finder.py). Pace of an hour = median over its trains.
2. **Slow** = 0.8 s or more, the border above which the authors of the tables speak of adult males.
3. **Night** = sun more than 12° under the horizon, **day** = sun up, at the middle of the hour. Twilight is left out.
4. For each night hour with a train: slow (1) or not (0), minus the mean of the day hours with a train within 14 h. Average
   per visit. A visit needs two hours of each kind. Dates with trains at most two days apart are one visit.
5. Each visit weighs the same. p from 20,000 random signs, two-sided.

The 14 h, the two hours and equal weights were fixed on the first visits, with the sun turned to random hours, before we looked
at the real night and day. The first version of the train finder lacked the rule about marks halfway between clicks.

## Development

| Reading | Visits | Night minus day |
| --- | ---: | --- |
| **Share of slow hours** | 65 | **−0.14** (−0.21 to −0.06), p = .0004. Lower in 36, higher in 16, equal in 13 |
| Same, sun turned to random hours | 65 | chance −0.08 to +0.07 |
| Same, noise within 2 dB | 51 | −0.11 (−0.20 to −0.03) |
| Same, without trains steadier than 1% (machines) | 64 | −0.13 (−0.21 to −0.06) |
| Border at 0.7 s / 0.9 s | 65 | −0.08 / −0.11 |
| Hours with a slow pace, of all hours of the visit | 77 | −0.06 (−0.09 to −0.03) |
| Hours with a fast pace, of all hours of the visit | 77 | +0.01 (−0.02 to +0.04) |
| Pace inside slow hours | 38 | +3% (−2 to +9%) |

Visits before June 2016 gave −0.06 (19 visits, p = .35), later ones −0.17 (46, p = .0006). The median visit is −0.09.

## Can it be seen again?

About 54 of the reserved visits should be usable, judged from how many dates each has. With the sun turned at random and a drop
planted, 54 visits show a drop of 0.14 at p < .025 in 85% of tries, 0.12 in 72% and 0.10 in 57%. False alarms: 2%. The true drop may
well be smaller than the development value, because we chose the reading after seeing it. A miss would then be likely.

Losing 5 to 20% of all marks by night, as louder noise might do, moved the result by −0.01 to +0.03.

## Reading, fixed now

| Later years | We say |
| --- | --- |
| Fewer than 30 usable visits | Too few. Counts only. |
| Lower by night, p < .025, and both guards (noise, machines) lower by at least half as much | Off Monterey a slow pace is heard in a smaller share of night hours. Confirmed in later years. |
| p < .025, but a guard fails | Noise or a machine may explain it. Not shown. |
| .025 ≤ p < .05, lower | A weak repeat. Not confirmed. |
| p ≥ .05 | Not confirmed. If the 95% range stays above −0.07, half of the development value, we say it did not repeat. |
| Higher by night, p < .025 | The opposite. The development result is withdrawn. |

The hours with slow and with fast pace, out of all hours, then say whether slow ones are missing or fast ones added. All other lines
are reported and decide nothing.

## Strongest rivals

1. **Sound, not presence.** Slow whales may be as near by night but at a depth or angle that carries less far. One hydrophone cannot
   tell this from silence or leaving.
2. **The same whales speeding up past 0.8 s.** The unchanged number of fast hours speaks against it, but does not exclude it.
3. **Every second click missed by day.** A fast whale then looks slow. The table cannot show it. Sound from a sample of slow day
   trains could, and should be checked before the mechanism is discussed.
4. **Machines on daytime boats.** The guard drops only very steady ones.
5. "Slow" is not proof of a male. No size was measured.

## Replay

Put the daily tables (`data/BLED`) into `DATA_DIR/raw`. With numpy 2.3.5 and numba 0.68.1:

```sh
for step in trains noise count power slow score; do python3 -s -E experiments/monterey-rhythm/rhythm.py $step DATA_DIR; done
```

Expected: [development.txt](development.txt). The estimate of 54 also needs `visits.csv`, the visits by dates of the released table.
`trains`, `noise` and `score` with `--held-out` are run once, after this plan is public and its reviews are read.
