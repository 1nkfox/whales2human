# Choosing a local role at an observed start

T-813 · [#813](https://github.com/DenisSergeevitch/whales2human/pull/813) · @weals-theater with OpenAI Codex
· 22 December 2026 · exploratory

[Plan](https://github.com/weals-theater/whales2human/blob/7a45a21425e9092ccaa0c9675d986ca97870d98b/experiments/voiceprior-plan.md) · [Run](../../experiments/README.md#coda-813) · [Independent calculation](../../experiments/coda_813_check.py)

**Knowing which role finished longest ago failed to improve on
the order of last starts.** The two rules disagree on only 56 of
694 eligible occasions. The task is to recover a masked label at
an observed start. It cannot predict whether a start will happen.

[Earlier work](https://github.com/DenisSergeevitch/whales2human/pull/765)
compared early and late finishers. Here every rule sees the same
candidates without requiring them to call again.

## Records and decisions

Use DSWP and Assayag et al.
[S19A](../../SOURCES.md#s19a-retagged-deployment) records. Normalize
the numeric and Hebrew month spellings for March and May before
selecting the most annotated tag per calendar date (alphabetical
tie break). Of 3,933 rows on 23 tags, 3,185 remain on 14 dates.
Split into 157 REC excerpts. Sort by TsTo then source line. Rebuild
each call from its start and first n−1 intervals in 0.1 microsecond
ticks. Drop ten excerpts with invalid trains (under three clicks,
missing or nonpositive intervals, including one n=54 beyond 40
available interval columns). Then drop four with tied onsets.
No further excerpt has overlapping calls of the same local Whale
role. Exact boundary touches are allowed.

There are 90 retained excerpts through March 2015 and 53 from
April 2015, seven dates per period. Use equal date weights within
each period. Both periods were previously studied. Role codes apply
only within REC. Annotation, selection and repeated animals can
affect the scores. No identity, transmission, hearing or silence
is inferred.

At time t consider roles with starts in [t−10 seconds, t) and
all preceding calls finished by t. Require two or more candidates.
Resolve ties by smaller role number. A role outside this set counts
as a miss for every classifier (15 early and six late). H4 scores
the opening gap even then. Mean by start within date. Eligibility
uses retrospective file filters. Predictions use earlier calls only.

## Attempts to beat the controls

All rows reach 20 starts and three dates in each period. Values in
each cell follow the order of methods listed. The last column gives
minimum gains dropping each date in its period. Gains are absolute
accuracy differences in H1–H3 and reductions in ms in H4.

| Test | Starts / files, early then late | Early | Late | Worst gains, early then late |
|---|---|---|---|---|
| H1 finish / start | 441 / 51, 253 / 32 | .63469 / .65271 | .65770 / .68355 | −.03144, −.03015 |
| H2 nearest / finish / earliest projection | 162 / 32, 91 / 24 | .72425 / .72968 / .76116 | .68436 / .72485 / .69376 | −.07776 / −.07337, −.11390 / −.04800 |
| H3 clicks / calls / finish | 441 / 51, 253 / 32 | .47595 / .52297 / .63469 | .54876 / .61325 / .65770 | −.06007 / −.17478, −.07807 / −.13822 |
| H4 finish / median / recent, ms | 441 / 51, 253 / 32 | 43.458 / 40.869 / 48.232 | 38.467 / 40.432 / 52.667 | −4.814 / +1.238, +.376 / +10.237 |

1. **H1** compares the earliest completion among the last calls
   of each candidate with the earliest onset of those same calls.
   They disagree 32 times early and 24 late. Neither period reaches the required
   two-point gain for completion. This choice of last onset matters.
   Taking each candidate's *first* start within the window instead
   lowers onset accuracy to .52697 and .54831. Against that weaker
   rule completion would pass, with minimum omission gains of .09233
   and .07206. This sensitivity changes the comparison to one with
   different calls and cannot establish added value of end times.
2. **H2** requires two starts per candidate in the window. Project
   the next start by adding the latest personal onset interval to
   the last start. Choose the nearest projection to t. The required
   five-point gains over earliest finish and earliest projection
   both fail. On input line 3413 both controls win.
3. **H3** chooses the fewest clicks summed over calls starting in
   the window. It loses to fewest calls and earliest finish, missing
   three points against each. Both beat it on line 3235.
4. **H4** copies the last first gap of the earliest finisher. Mean
   absolute error drops 9.90% and 26.96% relative to copying the most
   recent finisher, but rises 6.33% early and drops only 4.86% late
   against the median of candidate gaps. The target was 5% against
   both. On line 2781 H1 misses where onset wins, and H4 loses
   436.74 vs 225.67 and 14.61 ms. Line counts include the header.

## Removing possible coincidences

Exclude 36 excerpts with any marks from distinct roles within
2 ms inclusive. This can remove genuine activity. The 154 early
and 105 late starts still favour onset (.711 vs .677, .697 vs .646).
H2 now has 52 and 30 starts and scores .822 vs .696 / .796, then
.697 vs .826 / .710. H3 scores .483 vs .526 / .677 and .536 vs
.556 / .646. H4 gives 38.89 vs 39.92 / 48.65 and 38.38 vs 45.95 /
62.89 ms. Its early gain over the median still falls below 5%.
An independent reader using decimal conversion and reconstructed
click positions reproduces 24 summary rows to seven decimal places.
Neither implementation establishes how roles were annotated.

## Date means

N applies to H1, H3 and H4. M applies to H2. Same score order as above.

| Date | N | M | H1 | H2 | H3 | H4, ms |
|---|---:|---:|---|---|---|---|
| 2014-04-16 | 32 | 11 | 0.562 / 0.500 | 0.909 / 0.818 / 0.727 | 0.500 / 0.469 / 0.562 | 41.4 / 31.0 / 33.2 |
| 2014-04-24 | 19 | 12 | 0.842 / 0.842 | 0.917 / 0.917 / 0.917 | 0.684 / 0.789 / 0.842 | 11.3 / 17.3 / 31.3 |
| 2014-04-29 | 15 | 7 | 0.467 / 0.600 | 0.857 / 0.429 / 1.000 | 0.267 / 0.267 / 0.467 | 111.5 / 86.8 / 71.9 |
| 2015-03-02 | 99 | 37 | 0.677 / 0.687 | 0.622 / 0.730 / 0.730 | 0.485 / 0.556 / 0.677 | 40.2 / 45.9 / 63.7 |
| 2015-03-19 | 91 | 26 | 0.571 / 0.593 | 0.500 / 0.577 / 0.577 | 0.451 / 0.495 / 0.571 | 48.4 / 47.9 / 60.8 |
| 2015-03-26 | 99 | 37 | 0.707 / 0.707 | 0.703 / 0.919 / 0.784 | 0.515 / 0.586 / 0.707 | 19.7 / 30.4 / 45.7 |
| 2015-03-31 | 86 | 32 | 0.616 / 0.640 | 0.562 / 0.719 / 0.594 | 0.430 / 0.500 / 0.616 | 31.8 / 26.7 / 31.2 |
| 2015-04-01 | 60 | 27 | 0.633 / 0.633 | 0.778 / 0.778 / 0.815 | 0.567 / 0.550 / 0.633 | 36.5 / 33.8 / 38.7 |
| 2015-04-07 | 9 | 6 | 0.778 / 0.778 | 0.667 / 0.833 / 0.667 | 0.444 / 0.667 / 0.778 | 35.9 / 25.9 / 18.8 |
| 2015-04-10 | 39 | 17 | 0.667 / 0.667 | 0.529 / 0.706 / 0.647 | 0.487 / 0.487 / 0.667 | 21.3 / 29.6 / 45.1 |
| 2016-04-12 | 45 | 9 | 0.400 / 0.422 | 0.667 / 0.444 / 0.444 | 0.467 / 0.533 / 0.400 | 31.3 / 29.8 / 42.3 |
| 2016-04-24 | 19 | 6 | 0.789 / 0.789 | 0.500 / 1.000 / 0.833 | 0.579 / 0.684 / 0.789 | 16.7 / 28.2 / 54.7 |
| 2016-05-12 | 59 | 16 | 0.746 / 0.814 | 0.750 / 0.812 / 0.750 | 0.661 / 0.644 / 0.746 | 52.7 / 63.3 / 82.4 |
| 2016-05-13 | 22 | 10 | 0.591 / 0.682 | 0.900 / 0.500 / 0.700 | 0.636 / 0.727 / 0.591 | 74.8 / 72.3 / 86.7 |

**Next test.** Repeat on unseen dates with independently annotated roles, comparing last start and finish only where their rankings disagree.
