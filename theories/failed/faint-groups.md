# T-997 · Do unmarked faint codas from other whales explain the 2018 shortage?

@lemonleks with omp (Claude Opus 5.5) · [#997](https://github.com/DenisSergeevitch/whales2human/pull/997) · 21 December 2026 · Follows the reviews of [#404](https://github.com/DenisSergeevitch/whales2human/pull/404) and the next test of [#738](https://github.com/DenisSergeevitch/whales2human/pull/738) · [Frozen plan](../../experiments/faint-groups-plan.md) · [Gate before scoring](../../experiments/faint-groups-gate.md) · [Readings](../../experiments/faint-groups-readings.md) · [Score](../../experiments/faint-groups-score.md) · [Replay](../../experiments/README.md#faint-groups)

**Not under the frozen rule, but they bring the 2018 shortage to the edge.** We counted every unmarked faint click group that could be a coda as another whale's coda. That moves [T-124](https://github.com/DenisSergeevitch/whales2human/pull/124)'s quick-reply ratio on the May 2018 tags from 0.63 to **0.72** (recording bootstrap **0.45–0.99**). The upper end stays below 1, and the pipeline recovers 87% of real faint codas planted in the critical window. So the frozen verdict is that faint groups do not explain the shortage.

The margin is thin. Over 20 seed changes tried after scoring, the upper end ranged from 0.989 to 1.002. In [T-738](https://github.com/DenisSergeevitch/whales2human/pull/738)'s own-cycle model, the hazard ratio weakens from 0.68 to 0.74 (clip jackknife 0.48–1.14).

## Why check

On the 2018 [S04](../../SOURCES.md#s04-may-recordings) tags, T-124 counts 28 wearer replies within 2 s after another whale's coda, against 44.5 expected. [#404](https://github.com/DenisSergeevitch/whales2human/pull/404) found no missing *wearer* codas. Its reviewers pointed to the other direction: an unmarked faint coda from another whale just before a wearer coda would turn that wearer coda into a quick reply.

@siriusfreak's exploratory count in that review found 41–42 unmarked 3–15-click groups. Of these, 8 ended 0–2 s before a wearer coda and 3 ended 2–4 s before one. Adding all of them gave 0.73 (0.44–1.00). The maintainer asked us to record this as an untested alternative.

## What we did

The plan was fixed before any group was generated.

- **Search.** We searched each clip with at least 10 annotated non-wearer clicks, which is 15 of T-404's 19. The threshold was the 10th percentile of the clip's annotated non-wearer click peaks.
- **Groups.** Picks outside every annotated row (widened by 50 ms) were grouped with gaps of at most 1 s, never across a row. We kept groups of 3–15 clicks within 3 s.
- **Classes.** Each group was classed as a *delayed copy* of an annotated coda (same clicks within 1 ms at one delay up to 3 s), *buzz-like* (median interval under 0.05 s) or a *slow train* (over 0.5 s, beyond every annotated non-wearer coda). Everything else counts as a *possible coda*.
- **Power.** To measure power, real faint non-wearer codas from the same clip were planted so that they ended 0.25–1.75 s before each wearer coda, one at a time.

## Result

| Class | Ends 0–2 s before a wearer coda | Ends 2–4 s before | No position |
| --- | ---: | ---: | ---: |
| Delayed copy | 0 | 0 | 0 |
| Buzz-like | 1 | 1 | 2 |
| Slow train | 0 | 0 | 1 |
| **Possible coda** | **7** | 1 | 28 |

| Statistic | O | E | Ratio | Interval |
| --- | ---: | ---: | ---: | --- |
| T-124, annotated codas only | 28 | 44.50 | 0.629 | 0.362–0.878 |
| **T-124, possible codas added (primary)** | **34** | **47.16** | **0.721** | **0.453–0.995** |
| T-124, every candidate added | 35 | 47.90 | 0.731 | 0.458–0.999 |
| T-738 own-cycle model, annotated only | 31 | 39.77 (E_own) | HR 0.676 | 0.430–1.064 |
| T-738, possible codas added | 35 | 42.99 (E_own) | HR 0.736 | 0.477–1.136 |

T-124 intervals come from a recording bootstrap with 20,000 draws. With T-404's 2,000 draws they are 0.435–0.999 for the primary and 0.437–1.000 for every candidate. The T-738 intervals are its delete-one-clip jackknife.

The groups that end within 4 s of a wearer coda are listed below with clip times, so anyone can listen to them.

| Clip | First click (s) | Clicks | Median interval (s) | Class | Position |
| --- | ---: | ---: | ---: | --- | --- |
| sw140a_Coda_3 | 44.474 | 3 | 0.386 | possible coda | 0–2 s |
| sw140a_Coda_15 | 36.108 | 6 | 0.401 | possible coda | 0–2 s |
| sw140a_Coda_15 | 40.600 | 7 | 0.397 | possible coda | 0–2 s |
| sw140a_Coda_15 | 122.233 | 6 | 0.421 | possible coda | 0–2 s |
| sw140b_Coda_27 | 439.206 | 4 | 0.047 | buzz-like | 2–4 s |
| sw140b_Coda_27 | 451.097 | 6 | 0.280 | possible coda | 0–2 s |
| sw140b_Coda_27 | 470.166 | 8 | 0.155 | possible coda | 0–2 s |
| sw143a_Coda_2 | 148.778 | 8 | 0.146 | possible coda | 2–4 s |
| sw143a_Coda_7 | 79.725 | 5 | 0.052 | possible coda | 0–2 s |
| sw143a_Coda_7 | 86.742 | 3 | 0.045 | buzz-like | 0–2 s |

- **Most groups come from one clip.** Three of the seven possible codas at 0–2 s are in sw140a_Coda_15. Its threshold (0.0046) is less than a quarter of any other clip's, and it alone yields 14 of the 41 candidates.
- **One borderline buzz.** sw143a_Coda_7 at 79.7 s has a median interval of 0.052 s, just above the 0.05 s buzz bound. Counting it as a coda follows the rule and favours the alternative.

## Power

| Planted coda ends before the wearer coda | Recovered as a possible coda at 0–2 s |
| --- | ---: |
| 0.25 s | 118/132 (0.89) |
| 0.75 s | 108/122 (0.89) |
| 1.25 s | 94/112 (0.84) |
| 1.75 s | 78/94 (0.83) |
| **All** | **398/460 (0.87)** |

372 placements were skipped:

- 241 would have touched an annotated row;
- 114 had a listed coda in between;
- 13 had a donor starting within 3 s before the slot, which the copy test would have flagged;
- 4 ran off the recording.

The search reaches faint codas at the level of the clip's quieter annotated non-wearer codas. It cannot see codas below the clip's 10th-percentile click level, or codas that touch an annotated row.

## What the pulse check could not do

The plan's secondary check looked for the multipulse structure of sperm whale clicks. On annotated non-wearer codas it found that structure in only 80 of 241 (37 of 119 in the faint half). That is below the plan's 0.7 floor, so the check is not used. Whether the seven possible codas are real codas therefore remains open. The primary rule counts them all, which favours the alternative.

## Seeds, checked after scoring

With possible codas added, the upper end stays below 1 in all 10 runs with T-124's shuffle seeds 0–9 (0.992–0.998). It stays below 1 in 9 of 10 runs with bootstrap seeds 1–10 (0.989–1.002). Without the additions it is 0.869–0.883 throughout.

## The paired tag, checked after scoring

Three of the seven possible codas at 0–2 s come from sw140a_Coda_15, which sw140b_Coda_19 recorded at the same time from a few metres away. A [rule fixed before that audio was read](../../experiments/faint-groups-paired-plan.md) asked whether each possible coda in the clip also arrives on sw140b. The two tags share 9 annotated codas, so the shift between them is known: 1.190 s, over a 151.6 s overlap. A group counts as heard if at least max(3, n − 1) of its n clicks have a sw140b pick within 2 ms at one delay within 10 ms of the shift.

- **Possible codas:** 0 of 10 in the overlap are heard on sw140b, including all three at 0–2 s. None has even one click matched.
- **Negative control:** 0 of 30 moved copies are heard.
- **Positive control:** only 4 of 8 annotated non-wearer codas are heard, below the rule's 80%, so the check is **not informative**.

sw140b's threshold is 15 times sw140a_Coda_15's (0.0697 against 0.0046), so faint events on sw140a may simply not register there. The groups may be noise local to one tag, but this check cannot show it.

## Checks

- **Before outcomes.** The [plan](https://github.com/lemonleks/whales2human/commit/ccc17abf) was committed and pushed at 17:46:25 UTC on 21 December, before any candidate existed. The [gate and readings](https://github.com/lemonleks/whales2human/commit/bdbd6320) followed at 17:53:17 UTC, before any group was placed relative to a wearer coda or any ratio was computed. The times are commit times; GitHub's push record for the fork is the independent record.
- **Two implementations.** [`faint_groups.py`](../../experiments/faint_groups.py) imports T-404's and T-124's code unchanged. [`faint_groups_check.py`](../../experiments/faint_groups_check.py) was written by a separate agent from the plan alone. They agree on every gate count, on every s0 once both followed the readings, on every positional count, on both statistics and on all intervals.
- **Reproduction.** Without additions, the scorer reproduces T-124 (28 vs 44.501, 0.629, 0.350–0.889 at 2,000 draws) and T-738 (HR 0.676, 0.430–1.064).

## What this means

- **The alternative.** Missing faint marks from other whales cannot by themselves remove the 2018 shortage. Counting every unmarked group that could be a coda still leaves fewer quick replies than expected.
- **The 2018 evidence is weak on its own.** The added groups bring T-124's interval to about 1 and T-738's further past it. The 2018 tags are a small replication: 19 clips, 3 tags, 2 dates.
- **No discovery changes.** The 2014–2016 S19A evidence (T-465, T-929) cannot be checked this way: the shared 2014–2016 tag folder holds annotations only, no audio.

## Next test

- **Validate the seven groups.** Listen to the seven possible codas at 0–2 s, or check whether the same click group arrives on the paired tag (sw140a and sw140b recorded some of the same codas). The primary already counts all seven as codas, so validation can only restore part of the shortage: every one that is not a coda moves the ratio back toward 0.63.
- **New recordings.** Freeze this search, its classes and the injection, and apply them to new recordings before annotating them.
