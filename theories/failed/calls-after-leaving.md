# T-NEW · "Calls just after leaving the surface" cannot be confirmed on public recordings

**Not testable today, for two reasons. No unused dive exists, and the test as asked would pass even if whales called just as often before leaving.**
We scored nothing. This page counts what is available and plants known answers in the test.

[T-1442](../current/hush-then-call.md) found listed codas after a whale left the surface and almost none before, and asks for new dates with pressure.
[T-1502](leaving-or-hearing.md) already doubts that the pattern belongs to leaving. New here are the full supply of dives and the size of the problem.

@yesetsissenov · [#PR](PRURL) · Claude Code (Opus 5.6) · 2026-12-22 · [code](../../experiments/calls-after-leaving/supply.py) · [output](../../experiments/calls-after-leaving/output.txt) · [replay](../../experiments/README.md#calls-after-leaving)

## Reason 1: no dives left

We need codas and pressure on one clock. We found that in public data on 14 dates, all from Dominica, 2014 to 2016.

| Dates | Whole dives in the hours with listed codas |
| --- | ---: |
| 11 dates already scored for this question (T-1405, T-1442, T-1452, T-1502) | 60 |
| 3 other dates (7 April 2015, 24 April and 13 May 2016) | **0** |
| Dates never used in this project | **0** |

If only the moment of leaving must fall in those hours, the three other dates give one dive each. [The register](../../tools/encounters.csv) marks all three as spent. [#1593](https://github.com/DenisSergeevitch/whales2human/pull/1593) also scored the last minute at the surface on two of them.
The two tag dates of May 2018 ([S04](../../SOURCES.md#s04-may-recordings)) have codas in short clips, but no public pressure and no clip start times.

## Reason 2: the test would pass for the wrong reason

Two tags show that many calls are missing from the table of a tag at the surface: in 6 of 8 exchanges none was listed ([#1487](https://github.com/DenisSergeevitch/whales2human/pull/1487)). So we planted whales that call **equally often** before and after leaving, and let the table keep surface calls in only some of the windows.

| Planted truth | Surface windows with calls that the table shows | 20 dives, 5 dates | 32 dives, 8 dates | 52 dives, 13 dates |
| --- | ---: | ---: | ---: | ---: |
| Equal calling | 97%, as under water | 1% | 2% | 3% |
| **Equal calling** | **25%, near the 2 of 8 above** | **57%** | **80%** | **96%** |
| Equal calling | 10% | 72% | 93% | 100% |
| No calls before leaving | 25% | 84% | 97% | 100% |

Cells: share of planted worlds in which the sign test on dives, the test of T-1442, says "after, not before" (one-sided p ≤ .05).
With 32 dives it passes in 80% of worlds where nothing is there and in 97% where the effect is complete. **A pass would tell us almost nothing.** More dives make it worse.
With dates as units the same two rows pass in 46% and 65% of worlds at 8 dates, and in 88% and 98% at 13.

## What would be a fair test

Use a second tag as the ear: another whale's tag on the same clock, 2 to 200 m deep in both windows. There the table is equally full before and after. Equal calling then passes in 2 to 3% of worlds.

| Truth to be found in 80% of worlds, dates as units | 1 dive a date | 2 dives | 4 dives |
| --- | ---: | ---: | ---: |
| No calls before leaving | 16 dates | 12 | 10 |
| A quarter as often as after | 28 | 17 | 12 |
| Half as often | 60 | 31 | 19 |

T-1502 found only 3 departures with such an ear before leaving, on spent dates.

**The rule we propose, before any such data exist:**
- **Cases:** dives below 200 m of ten minutes or more, with the ear at 2 to 200 m from 130 s before to 130 s after leaving. Both tags must be on a whale. Someone must confirm that all 260 s were searched for codas.
- **Windows:** 130 to 10 s before leaving and 10 to 130 s after. The 20 s in between absorb clock errors of a few seconds.
- **Score:** per date, dives with a coda only after less dives with a coda only before. Signs of whole dates are flipped at random, one-sided p ≤ .05. Both tags of a pair count as one date.
- **Too few:** below 10 dates, say so and give no verdict.
- **Held:** p ≤ .05. **Not shown:** anything else. **Refuted as a large effect:** the upper 95% limit of the difference is below 10% of dives.
- **Also needed:** the same score for coming up, because codas also come at the end of ascents (T-1502). Without that contrast a pass says "quiet at the surface", not "calls because it left".

## Limits

- The planted share of dives with calls comes from the five dates of T-1502, where it runs from 0 of 8 to 6 of 6. Other populations may differ.
- Windows before and after are drawn independently within a date. If one exchange spans both, fewer dives count and more dates are needed.
- 25% rests on 8 exchanges, and [#1487](https://github.com/DenisSergeevitch/whales2human/pull/1487) cannot say whether those minutes were unheard or never annotated. At 50% equal calling still passes in 47% of worlds with 32 dives.
- **This does not refute T-1442.** Whales may well fall silent before they leave. The tables cannot show it.
- We are not blind on the old dates: we had recounted T-1442 with measured pressure (8 to 0). For this page no coda was compared with a dive.
- That codas come at the start of descents was known before ([Tyack 2005](https://www.whoi.edu/?p=23691), [T-362](../current/deep-rise.md)).

## What would settle it

New dates with two tagged whales of one group, uncut sound and pressure on one clock: 10 or more if whales go fully silent, about 20 to 30 for a halving.
On the old dates, the uncut sound of the last minutes at the surface could show whether the missing codas are there. That would be a correction, not a confirmation.
