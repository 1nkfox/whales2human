# T-NEW · Do units that associate become more alike in coda timing?

**Not testable with the open tables. No plan is frozen and no score was taken on 2014–2019.** Owner @yesetsissenov, with Claude Opus 5.6.

## Question

After units spend more time together in year t, does the timing of the same coda type become more alike in year t+1? Learning from associates predicts yes. Fixed inheritance or a shared clan style predicts similarity that does not follow association.

## What was done before

- [T-1054](../../theories/failed/fusion-across-years.md) asked whether the joint 2019 record of F and U recovers their 2005–10 rhythms. It was inconclusive.
- [T-767](../../theories/current/unit-memory.md) and [T-1016](../../theories/current/unit-pairs.md) compared units between days and within a year.
- [T-659](../../theories/current/clan-pairs.md) compared Pacific clans across years after cancelling shifts shared by a year.
- [#1314](https://github.com/DenisSergeevitch/whales2human/pull/1314) showed why the clan, not the pair of clans, must be the unit of comparison.

New here: yearly association set against later similarity, and persistence of single Dominica units across years.

## Data

Five-click codas of single EC1 units in [S28V](../../SOURCES.md#s28v-caribbean-repertoires). Each coda takes the nearest median rhythm of the labelled types in [S01](../../SOURCES.md#s01-dominica-dialogues), 2005–2010. One date needs five codas of a type. Copies within 2 ms on a date count once, and are dropped if credited to two units. Yearly association comes from Table S4 of the supplement to [Konrad et al. 2018](../../SOURCES.md#s1054k-unit-association-history).

Development years are 2005–2010. Gaps from 2014–2019 were read by the program to sort codas into types and count dates. None were printed or compared.

## Why the association test fails

1. We found yearly association in open tables for one pair of units, F and U (.69 in 2008, .60 in 2009, .80 in 2010, .96 in 2015). Among six units there are 15 pairs, so one associating pair cannot reach a p below 1/15 = .067, even without noise.
2. That pair has no usable start. For 1+1+3 both units are usable only in 2010 and 2015, and they were already associating in 2008.
3. Both usable F dates in 2015 are also U dates. The check on days when the other unit was absent cannot be run for 1+1+3.
4. Both units of a pair are usable in years t and t+1 for only three pairs in 1+1+3 (A–J, A–S, J–S) and six in 5R1.

## Why the replacement also fails

We tried a simpler question. Does a unit keep its own timing from 2005–10 to 2014–19, after removing shifts shared by all units in a year? Eight units have two or more usable years. Six (1+1+3) or four (5R1) can be linked across both periods.

| | 1+1+3 | 5R1 |
| --- | ---: | ---: |
| Day-to-day SD, four gaps together | 53.3 ms | 21.1 ms |
| Difference between units, SD | 30.2 ms | 7.7 ms |
| Units differ within a year, 2005–10, p | .40 | .006 |
| Found if fully kept, at the observed size | 32% | 43% |
| Found if differences were twice as large | 76% | 81% |

A miss would not separate drift from noise. The power figures treat the day-to-day spread as known, so they are optimistic. A unit's mean also depends on which members were recorded.

## What would make it testable

- Yearly association for every pair of units, from the sighting records of the Dominica Sperm Whale Project.
- Several dates per unit and year, including dates without the other unit, for at least four associating pairs. Four is a guess, not a calculation.
- Known callers, so that a change in who was recorded is not read as a change in style.

## Replay

```sh
python -s -E experiments/unit-drift/coverage.py rsos211737_si_002.xlsx DominicaCodas.csv
python -s -E experiments/unit-drift/power.py rsos211737_si_002.xlsx DominicaCodas.csv
```

Needs NumPy and openpyxl. Outputs are in [coverage.txt](coverage.txt) and [power.txt](power.txt).
