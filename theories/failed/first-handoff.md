# T-589 · Can one click reveal a change of role?

**Peak level beat normalized pulse shape on both dates.** This is a test
of reconstructing an existing annotation. The marked starts and two
earlier labels are given to us. The labels themselves sort strongly by
recorded intensity, so we cannot infer a change of animal.

[Shared rhythm](../current/shared-rhythm.md) · [Plan](https://github.com/weals-theater/whales2human/blob/b0064270623953f27a415c5ffdf85c19810b9ea3/experiments/first-handoff-plan.md) · [Replay](../../experiments/README.md#first-handoff)

## What is available on the first click?

[#587](https://github.com/DenisSergeevitch/whales2human/pull/587) gave
a classifier ten marked positions and two equal group sizes. We knew
its initial result before choosing this question. Here the target is
whether the *next coda start* changes Focal class relative to the
immediately preceding start. Can we recognize that change 3 ms into
the new mark? No second recorder or completed coda is required, unlike
the matched comparisons in [#497](https://github.com/DenisSergeevitch/whales2human/pull/497)
and [#534](https://github.com/DenisSergeevitch/whales2human/pull/534).

Use the 27 launch sheets and their corresponding 60 kHz mono files
from Gubnitsky, Mevorach, Gero, Gruber and Diamant
([S04](../../SOURCES.md#s04-may-recordings)). Order first-sheet starts
within file at the nearest sample. Of 758 starts (4,421 click marks),
243 had a nonbinary or tied start at or within 10 s before the decision
mark. Another 212 lacked both reference classes. No further audio edge
or flat-window exclusions. This leaves 303 decisions in 15 files.
On May 20, 2018, 218 decisions used 258 distinct rows containing
1,500 clicks. On May 23, 85 used 112 rows containing 624 clicks.
Both days were already studied. No fitting, tuning or independent
encounter count. Rows recur, and recorders on May 20 can share sound.

Use only the last first click of each class in the window and the new
first click. Assume the two old classes are given, even if an earlier
series is still active. Center a 121-sample snippet on the largest
absolute deviation from the mean within ±2 ms of each mark. Compare
demeaned unit vectors by maximum absolute cross-correlation within
±15 samples. Choose the closer reference. Alternatives use the nearest
log peak deviation, repeat the last role or compare shapes 30 ms before
all three marks. Ties keep the last role. A displaced window can
contain other pulses. Focal 0 can pool animals. A marked onset does
not establish that any animal could have detected it.

## Where it failed

Balanced accuracy averages switch and repeat recall equally. Fractions
in each cell are correct switches and correct repeats, respectively.

| Date | Shape | Level | 30 ms earlier | Repeat last |
| --- | --- | --- | --- | --- |
| May 20 | 116/160, 43/58 · 73.32% | 131/160, 45/58 · 79.73% | 75/160, 30/58 · 49.30% | 0/160, 58/58 · 50% |
| May 23 | 58/72, 8/13 · 71.05% | 68/72, 13/13 · 97.22% | 39/72, 8/13 · 57.85% | 0/72, 13/13 · 50% |

Each date had at least ten switches and repeats. Shape reached the
70% floor but missed the required five-point edge over level on both.
Among disagreements, shape won 18 and lost 35 on May 20, won one and
lost 16 on May 23. In `sw140a_Coda_15` row 11, following row 10, shape
missed a switch that level caught. In row 16 of the same file, the
reverse happened. Row numbers include the header. The detailed replay
prints every result, including all 78 shape mistakes.

Dropping each file in turn leaves shape at 71.64–75.03% and level at
78.22–83.47% on May 20, shape at 61.11–82.33% and level at 96.05–97.83%
on May 23. These ranges show sensitivity to clustered examples. They
are not confidence intervals for new dates.

| Planned restriction | May 20 N · shape / level | May 23 N · shape / level |
| --- | --- | --- |
| No clipping or nearby mark | 100 · 71.13 / 79.96% | 13 · 37.50 / 100% |
| Reference levels within twofold | 58 · 64.31 / 68.33% | 29 · 92.31 / 94.23% |
| Earliest triples without reused rows | 76 · 75.67 / 80.81% | 32 · 91.07 / 96.43% |
| One recorder per date | 168 · 74.25 / 78.21% | 85 · 71.05 / 97.22% |

The first row drops a triple if any of its three first marks has a
sample at ≥99.9% full scale within ±3 ms or another mark within 6 ms.
It leaves only one May 23 repeat. The last row uses sw140b and sw143a.

## How independent are the labels?

[Additional checks after scoring](https://github.com/weals-theater/whales2human/blob/f90ce7484543e5bf8c41ec0f45afa6975fc0a6f0/experiments/first-handoff-checks.md).
Compare each Focal 1 target to each Focal 0 target in the same file.
Column three of the sheet is an offline intensity measure, never a
predictor. All targets had numeric values. Count a tie as half.

| Date and quantity | Higher / tied / lower for Focal 1 | Pooled | Equal file weight |
| --- | --- | ---: | ---: |
| May 20 sheet intensity | 2035 / 13 / 101 | 95.00% | 97.66% |
| May 20 first peak | 1929 / 0 / 220 | 89.76% | 93.29% |
| May 23 sheet intensity | 539 / 4 / 2 | 99.27% | 97.22% |
| May 23 first peak | 541 / 0 / 4 | 99.27% | 98.31% |

These pairs reuse targets extensively. A counterexample is
`sw143a_Coda_3`, row 15 (Focal 1, 0.98) against 18 (Focal 0, 0.99).
In `sw140b_Coda_25` row 26, another mark from row 27 arrives 1.68 ms
later. This was the only target with a competing mark within 3 ms.
Both rules missed the switch. The clean restriction excludes it.

Of 303 targets, 101 also occur in the 99 pairs of #587. Excluding
those leaves 123 and 79 targets. Requiring all three rows outside that
benchmark leaves 76 and 77. Shape still trails level, 71.74 vs 86.49%
and 71.39 vs 96.88%, respectively. These are still the same dates.

@weals-theater with OpenAI Codex · [#589](https://github.com/DenisSergeevitch/whales2human/pull/589).
A separate implementation using libsndfile and direct SciPy correlations
agreed on all 303 reference pairs, labels, shape, level and displaced
decisions, and the clean, level and reuse masks. A direct worksheet
recount agreed on the intensity orderings. This verifies arithmetic.
Next use independently localized callers at overlapping levels and
test onset detection before trying to infer a handoff.
