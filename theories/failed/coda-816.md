# Roles at the edges of recorded excerpts

T-816 · [#816](https://github.com/DenisSergeevitch/whales2human/pull/816) · @weals-theater with OpenAI Codex
· 22 December 2026 · exploratory

[Plan](https://github.com/weals-theater/whales2human/blob/151af0046d6e371b65e490b1865f7bbb814c1e3c/experiments/voicepivot-plan.md) · [Run](../../experiments/README.md#coda-816) · [Independent calculation](../../experiments/coda_816_check.py)

**The opening and final roles matched less often than expected
under a within-excerpt permutation.** Both exceeded interior
adjacent matching, but both controls had to be beaten. Fewer roles
switched near the edges, opposite to the proposed direction.

This retrospective check concerns positions in annotations. It does
not locate [bout closure](https://github.com/DenisSergeevitch/whales2human/pull/297)
or define [silence](https://github.com/DenisSergeevitch/whales2human/pull/258)
from an unmarked interval.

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

Retain excerpts with six or more calls and at least two roles.
First and last refer to starts, including when durations overlap.
Average one score per eligible excerpt within date. Both periods
exceed 20 files over at least three dates for each main test.

## Results and counterexamples

| Test | Files early / late | Early | Late | Minimum gains omitting one date, early then late |
|---|---:|---|---|---|
| H1 endpoints / permutation / interior | 50 / 32 | .34082 / .43317 / .31310 | .37738 / .44819 / .27556 | −.12762 / −.02017, −.14026 / +.00626 |
| H2 edge / interior switches | 50 / 32 | .53044 / .68690 | .43988 / .72444 | −.18716, −.31873 |
| H3 final / first / median interior gap, ms | 50 / 32 | 3893.05 / 3483.32 / 3367.51 | 3821.20 / 3670.89 / 3441.63 | −6.87% / +7.99%, −5.78% / −2.86% |
| H4 final / zero / first extension, ms | 44 / 26 | 2.48 / 0 / 2.87 | 11.67 / 0 / 13.20 | −26.37 / −36.36, +6.26 / −16.04 |

1. **H1.** With n calls and role counts k, the chance of equal
   endpoint labels under permutation is the sum of k(k−1) over
   roles divided by n(n−1). The other control is mean equality on
   adjacent transitions excluding the first and last transition.
   Neither period clears ten percentage points over permutation.
   In sw090a002_13069 the endpoints differ despite an internal
   match rate of .889 and permutation expectation of .591.
2. **H2.** Average the switch indicators at the first and last
   transitions. Compare with all remaining transitions within each
   excerpt. Instead of the required eight-point gain, edge rates
   drop 15.65 and 28.46 points. In sw103a002_10701 both edges
   repeat the role while every internal transition switches.
3. **H3.** Compare ratios of period means. The last onset gap exceeds
   the first by 11.76% early and 4.09% late. Against the within-file
   median interior onset gap the gains are 15.61% and 11.03%. All
   four gains had to reach 15%. In sw090a004_29203 the final gap
   was 97.1 ms vs 4916.8 and 4610.2.
4. **H4.** Match the final call to all earlier calls with the same
   role and number of clicks, requiring at least one match. Compare
   its duration minus the mean of all others with zero and with
   the corresponding difference for the first call of that matched
   set. The final extension falls short of 50 ms and of the first
   extension. In sw106a004_30637 the contrast was −279.69 ms vs
   +156.72 ms for the first matched call.

## Excluding possible coincidences

Drop the 36 retained excerpts with any cross-role marks within
2 ms inclusive. Genuine coincidences can also be lost. H1–H3 retain
29 early and 17 late files. H4 retains 27 and 16. Each has seven
dates per period but all late comparisons fall below 20 files.

- H1 gives .466 / .454 / .318 and .298 / .427 / .267. The early
  contrast with permutation changes sign.
- H2 gives .533 / .682 and .494 / .733.
- H3 gives 3889 / 3540 / 3269 and 4307 / 3360 / 3640 ms.
- H4 gives 33.60 / 0 / −8.92 and 19.86 / 0 / 22.46 ms.

A separate reader and calculation using explicit unordered pairs
reproduces all 16 summary rows to seven decimal places. This checks
the arithmetic. File cuts and local role assignment remain potential
sources of edge effects.

## Date means

N applies to H1–H3 and M to H4. Same score order as above.

| Date | N | M | H1 | H2 | H3, ms | H4, ms |
|---|---:|---:|---|---|---|---|
| 2014-04-16 | 3 | 2 | 0.333 / 0.348 / 0.228 | 0.667 / 0.772 | 1285.7 / 5873.8 / 2870.7 | -131.9 / 0.0 / 84.8 |
| 2014-04-24 | 2 | 2 | 0.500 / 0.504 / 0.185 | 0.500 / 0.815 | 4807.4 / 284.9 / 3245.6 | -40.9 / 0.0 / 93.6 |
| 2014-04-29 | 2 | 2 | 0.000 / 0.398 / 0.528 | 0.500 / 0.472 | 4596.1 / 1152.9 / 3799.5 | 39.5 / 0.0 / -149.0 |
| 2015-03-02 | 10 | 8 | 0.500 / 0.479 / 0.306 | 0.450 / 0.694 | 4200.4 / 3737.4 / 3474.6 | -48.2 / 0.0 / 16.6 |
| 2015-03-19 | 4 | 3 | 0.500 / 0.381 / 0.271 | 0.625 / 0.729 | 4802.9 / 4331.0 / 2785.4 | 175.6 / 0.0 / -39.8 |
| 2015-03-26 | 14 | 14 | 0.286 / 0.470 / 0.284 | 0.571 / 0.716 | 2852.7 / 4083.1 / 3752.1 | 16.8 / 0.0 / 0.3 |
| 2015-03-31 | 15 | 13 | 0.267 / 0.453 / 0.390 | 0.400 / 0.610 | 4706.1 / 4920.2 / 3644.8 | 6.4 / 0.0 / 13.6 |
| 2015-04-01 | 6 | 5 | 0.333 / 0.460 / 0.259 | 0.500 / 0.741 | 3069.0 / 3641.3 / 3292.0 | -4.1 / 0.0 / 15.7 |
| 2015-04-07 | 2 | 1 | 0.500 / 0.445 / 0.420 | 0.500 / 0.580 | 1806.5 / 2428.2 / 3397.7 | 42.8 / 0.0 / -42.8 |
| 2015-04-10 | 5 | 5 | 0.600 / 0.499 / 0.272 | 0.600 / 0.728 | 3000.5 / 1508.2 / 3760.7 | -4.3 / 0.0 / 4.0 |
| 2016-04-12 | 8 | 5 | 0.375 / 0.399 / 0.291 | 0.562 / 0.709 | 6282.5 / 5559.4 / 3023.9 | -14.2 / 0.0 / 44.8 |
| 2016-04-24 | 2 | 2 | 0.000 / 0.396 / 0.349 | 0.000 / 0.651 | 3886.4 / 6869.9 / 3961.5 | 16.5 / 0.0 / 6.2 |
| 2016-05-12 | 6 | 6 | 0.833 / 0.487 / 0.158 | 0.417 / 0.842 | 4807.2 / 2408.0 / 3560.5 | 44.1 / 0.0 / 64.5 |
| 2016-05-13 | 3 | 2 | 0.000 / 0.451 / 0.179 | 0.500 / 0.821 | 3896.2 / 3281.2 / 3095.2 | 0.8 / 0.0 / -0.1 |

**Next test.** Repeat with starts and stops selected independently of the annotations in long continuous recordings.
