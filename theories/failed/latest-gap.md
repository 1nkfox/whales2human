# T02 · Does a fresher cue make a better forecast?

**Repeating the tag wearer's last opening was more accurate than the update on all nine
dates.** Replacing an older cue from another voice with the latest one
reduced error on the seven early dates, but increased it on both May
dates. This particular forecast failed to transfer.

At another source's second click, take the gap between its first two
clicks. Call that source A and the wearer B. Predict the first gap of B's
next marked call, provided B starts within five seconds. This question
differs from [W03](../../discoveries/paired-starts.md), which selected
pairs after both voices had started.

## What to compare

1. **Last** repeats B's most recent first gap.
2. **Own** averages B's last two first gaps.
3. **Context** averages those two gaps and the preceding non-focal gap.
4. **Update** substitutes A's current first gap for the preceding non-focal one.

All four use the same returns. The previous non-focal call could belong
to a different animal. Nothing is fitted. The table gives mean absolute
errors in ms, averaging the dates equally within each collection.

| Date | Scored | Last | Own | Context | Update |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 7 | 3.38 | 3.56 | 22.09 | 13.66 |
| 2014-04-24 | 9 | 7.78 | 6.13 | 9.65 | 11.21 |
| 2014-04-29 | 2 | 13.73 | 24.33 | 120.76 | 59.47 |
| 2015-03-02 | 136 | 29.36 | 34.28 | 40.08 | 42.05 |
| 2015-03-19 | 16 | 24.67 | 26.83 | 35.49 | 27.26 |
| 2015-03-26 | 38 | 19.38 | 19.23 | 33.19 | 26.44 |
| 2015-03-31 | 7 | 21.88 | 25.70 | 49.04 | 49.91 |
| **[S01](../../SOURCES.md#s01-dominica-dialogues)** | **215** | **17.17** | **20.01** | **44.33** | **32.86** |
| 2018-05-20 | 38 | 28.45 | 37.67 | 49.20 | 52.52 |
| 2018-05-23 | 23 | 10.54 | 17.80 | 25.14 | 36.71 |
| **[S04](../../SOURCES.md#s04-may-recordings)** | **61** | **19.49** | **27.74** | **37.17** | **44.62** |

Update beats Last on 75/215 and 19/61 individual returns. A real gain
over Context can coexist with poor performance against B's own history.

## Two revealing exchanges

- On April 29, [S01](../../SOURCES.md#s01-dominica-dialogues) row 3514
  opened with 425.54 ms. The wearer's row 3515 followed with 404.19 ms.
  Update missed by 18.83 ms against 136.93 ms for Context. This date has
  only two cases. Removing it cuts the average gain from 11.47 to 3.17 ms,
  below the planned 5 ms. Dropping March 2, the largest day, gives 13.71 ms.
- On May 23, [S04](../../SOURCES.md#s04-may-recordings) sheet
  `sw143a_Coda_7`, row 23 began with 25.30 ms. The next wearer opening
  (24) lasted 476.82 ms. Update missed by 148.05 ms, Last by 3.97 ms.
  Even with 1.93 s between the cue and B's start, shifting toward the other
  voice was costly. Row numbers include headers.

## Try to explain the apparent gain

The [plan and decision log](../../experiments/next-gap-plan.md) fixed the
rule before these scores. Dates were reused from launch work. All six
spent dates stayed out. Cyclically shifting the new cue within each
recording (999 draws) preserves local inventories and circular order.
The mean gain over Context was +4.95 ms vs +11.47 observed on S01
(208 movable, add-one tail .001), and −7.72 vs −7.45 on May (55 movable,
tail .463). Shifting one feature breaks its association with the immediate
history too. A small tail cannot establish imitation. Removing either May
day still leaves a loss of 3.32 or 11.58 ms.

| Change, applied separately | S01 gain in ms | May gain in ms |
| --- | ---: | ---: |
| Swap tags on four dates / include disputed May sheet 27 | +1.94 (218) | −7.27 (69) |
| Require more than 100 ms of lead | +10.02 (202) | −7.34 (58) |
| All five gaps 15–500 ms, post hoc | +13.64 (192) | −8.58 (56) |
| No interleaving in either opening, omit May 23 sheet 8, post hoc | +12.92 (76) | −15.85 (31) |

Counts in parentheses are returns. The last two checks use outcome
information, so they diagnose errors only.

## Who is in the sample?

Use [Sharma et al.](../../SOURCES.md#s01-dominica-dialogues) role 1
and [Gubnitsky et al.](../../SOURCES.md#s04-may-recordings) Focal 1 as
the wearer. S01's [annotation methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11076547/)
use acoustic properties to assign sources. We use the supplied labels
independently of timing agreement. We cannot resolve all echoes or identify
individuals from these tables. Arrival on one instrument does not prove
that a particular whale heard the cue. A shared activity can drive both
rhythms.

Use one S01 tag per date and the launch May inventory without duplicate
excerpts. Eight sheets have blank focal labels (243 calls) and one is
disputed (84 calls). From the rest, forecast once per last B start,
requiring recent history and no intervening B start by A's second click.

| Funnel | S01 | May |
| --- | ---: | ---: |
| Calls / clicks | 2,453 / 13,891 | 431 / 2,402 |
| Wearer calls | 860 | 248 |
| Incomplete cue / insufficient history | 4 / 1,106 | 0 / 65 |
| Already started / conflicting cue marks | 61 / 10 | 15 / 0 |
| Pending forecast | 102 | 25 |
| Issued | 310 | 78 |
| No recorded return in time / disputed target | 72 / 23 | 17 / 0 |
| Scored | 215 | 61 |

An unobserved return is not evidence of silence. This cannot tell whether
B replied. Test the next opening on new synchronized tags with localized
callers, checking extra predictive value against Last from the outset.

[Replay](../../experiments/README.md#next-opening) · [Open question](../current/shared-rhythm.md) · [PR #5](https://github.com/DenisSergeevitch/whales2human/pull/5)
