# T-2367 · Can the first voice warn us when the second will be hard to time?

**Retire this warning.** When the first voice's fifth click came unexpectedly
early or late, we widened the forecast window for the next voice's fifth
click. On seven development dates that saved **0.59%** of the timing loss,
short of the planned 1%. On six later dates it **cost 2.26%**. On both
sets the same total window width was better spent scaling every window
on a date by the same factor.

@venglov with OpenAI Codex · 2026-12-23 · [#2367](https://github.com/DenisSergeevitch/whales2human/pull/2367)
· [frozen plan](https://github.com/venglov/whales2human/blob/01763b787727eef3be60514d4ebc5dabdd1ad852/experiments/fifth-uncertainty/plan.md)
· [replay](../../experiments/README.md#fifth-click-uncertainty)
· exploratory reuse of [S01](../../SOURCES.md#s01-dominica-dialogues).

## What we could predict

Nearby voices often have [similar tempos](../current/tempo-agreement-scale.md).
That leaves a different question. Can one voice tell us **how precise**
a forecast of the next voice should be? [T-664](opening-width.md) tried
a change between calls to predict uncertainty at an opening. Here the
second voice B has already made four clicks.

For each of the two local roles A and B, find 24 calls on other development
dates with the most similar first three gaps, following
[T-743](../current/width-library.md). Predict the middle log gap to click five.
Use a window reaching the 20th smallest absolute error among those 24.
A warning means A's fifth mark fell outside that window at least 50 ms
before B's fourth mark. A and B must be consecutive starts within 5 s.

B's baseline already adjusts the width for recent misses by B and by
other roles in the same excerpt during the 30 s before A. With a warning,
widen that window by 40%. Otherwise narrow it by 10%. Leave the center
alone. Charge the full width plus ten times the distance outside the
window in natural log seconds. This rewards a tight window when it works
and penalizes a large miss. Lower is better. Only score a listed fifth
mark. We never predict whether B continues.

## What happened

Average within dates, then give each date one vote. Gains are baseline
minus updated score. Both panels met all sample minimums. In 687 and
117 pairs respectively the warning could change under rotation.

| Dates | Pairs | A warnings | Baseline | Updated | Rotated | Same total width | Gain and 95% date interval |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Development, 7 | 856 | 260 | .423495 | .421002 | .428836 | .417498 | +.002493 [−.002685, +.008446] |
| Already scored later, 6 | 223 | 33 | .340803 | .348509 | .350476 | .338869 | −.007706 [−.020648, +.003180] |

Rotating the warnings among the same ordered roles in the same excerpt
did worse than placing them correctly. But multiplying every baseline
width on each date by the ratio of total updated to baseline width
beat both. Both controls use hindsight. The second checks whether it
helped to spend extra width **on these particular calls**. Neither is a
live forecast. The intervals resample dates 10,000 times. Both include
zero. These observations cannot rule out a small benefit.

| Date | Tag | Issued | Scored | Warned among scored | Misses before → after | Baseline | Updated |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 106a | 28 | 18 | 4 | 4 → 4 | .637937 | .641745 |
| 2014-04-24 | 114b | 24 | 24 | 10 | 11 → 10 | .369620 | .353461 |
| 2014-04-29 | 119a | 10 | 10 | 0 | 2 → 2 | .298992 | .294751 |
| 2015-03-02 | 061b | 523 | 400 | 158 | 144 → 123 | .581820 | .574587 |
| 2015-03-19 | 078a | 87 | 85 | 30 | 27 → 25 | .415985 | .411935 |
| 2015-03-26 | 085a | 201 | 201 | 39 | 38 → 44 | .372997 | .380546 |
| 2015-03-31 | 090a | 118 | 118 | 19 | 23 → 20 | .287114 | .289991 |
| 2015-04-01 | 091b | 53 | 53 | 11 | 8 → 10 | .380371 | .376212 |
| 2015-04-07 | 097a | 16 | 16 | 3 | 2 → 2 | .329724 | .344295 |
| 2015-04-10 | 100b | 82 | 81 | 12 | 15 → 18 | .345941 | .340460 |
| 2016-04-24 | 115b | 5 | 5 | 1 | 1 → 1 | .375801 | .393026 |
| 2016-05-12 | 133b | 52 | 52 | 3 | 1 → 3 | .247881 | .238994 |
| 2016-05-13 | 134a | 17 | 16 | 3 | 5 → 5 | .365097 | .398066 |

Omitting each scoring date without refitting left gains of +.000215 to
+.004166 early and −.011025 to −.002654 later. Without the largest date
in each panel (2 March and 10 April), gains were +.001703 and −.010344.
The nominal 80% windows covered 72.25% → 73.87% early and 83.45% →
81.57% later by date. Calibration differs across these samples.

**Why fewer misses can be misleading.** Early, the warning rescued 40
misses while narrowing created 19. Later it rescued only two and created
nine. The update won on loss in 508/856 and 158/223 pairs with no ties.
Small savings can be outweighed by a few expensive misses. Post hoc,
giving each pair equal weight gave .467619 → .465584 and .332138 →
.330884. Both gains still fall below 1%. Pair weighting gives more say
to busy dates and reverses the later sign.

For example, on 1 April 2015, S01 lines 2773 → 2774 (header is line 1)
gave a warning even though B was inside both windows. Loss rose from
.477 to .667. Lines 2811 → 2812 gave no warning and narrowing lost a
hit (.403 → .413). On 2819 → 2820 widening rescued a miss (2.054 →
1.030). These illustrations were selected after scoring. The replay's
`--cases` table lists every pair, both miss flags and both losses.

## Could the warning have been early enough?

| Comparison | Development n, gain | Later n, gain |
| --- | ---: | ---: |
| A5 before B even started | 607, +.005914 | 185, −.005637 |
| B already underway at A5 | 249, −.014068 | 38, −.003618 |
| Require A5 at least 150 ms before B4 | 788, +.003598 | 213, −.005126 |
| Allow A5 up to 50 ms after B4, hindsight | 895, +.001889 | 237, −.009662 |
| Future warning loss minus actual warning loss | 600, +.004918 | 166, −.002096 |

A warning taken from A's first subsequent start within 5 s after B5
did worse early (.377218 vs .372299) and better later (.370008 vs
.372104). Restrict both scores to the same pairs with a valid future
cue. Future calls may reflect common conditions or influence in reverse.

The stricter margin removed 78 and 10 decisions. The permissive margin
added 42 and 14, including 17 and 9 scored cases where A5 followed B4.
These are stress tests, with no measured bound on arrival at either
whale. No A mark lay within 2 ms of B5 among the main pairs. Erasing
everything after B4 changed none of the 1,216 primary forecasts.

## Which observations counted

Sharma, Gero, Payne, Gruber, Rus, Torralba and Andreas (2024), Project
CETI and the Dominica Sperm Whale Project supplied the
[S01 dialogue table](../../SOURCES.md#s01-dominica-dialogues).
Gero and the field team collected and originally annotated the recordings.
The [plan](../../experiments/fifth-uncertainty/plan.md) lists the digest,
one tag per date and all excluded views. Kept 3,083 of 3,840 starts
(757 other-tag rows excluded), 12,087 and 2,934 usable marks through
click five in 103 and 40 excerpts. No training on the six later dates
or on parallel annotations. All 13 dates were previously used. Dates
can share animals and fitted libraries.

| Sequential screen | Development | Later |
| --- | ---: | ---: |
| Starts | 2,491 | 592 |
| No valid four-click prefix | 49 | 10 |
| First in excerpt | 99 | 40 |
| Tied starts | 12 | 9 |
| No role change | 831 | 203 |
| More than 5 s apart | 96 | 30 |
| No valid A5 in time | 351 | 62 |
| Marks within 2 ms across prefixes | 62 | 13 |
| Issued | 991 | 225 |
| No valid B5 after warning / no warning | 39 / 96 | 0 / 2 |
| Scored pairs / excerpts / distinct rows in pairs | 856 / 57 / 1,209 | 223 / 24 / 320 |

A row can end one pair and start another. Unmarked time cannot establish
silence. Labels draw on the source team's acoustic and field evidence,
but these are retrospective **local roles on one recorder**. There was
no waveform, movement, attachment or path check here. One whale split
across labels, echoes, shared activity, masking or uncertain boundaries
could produce clustered misses. These times establish neither hearing
nor a response. The next test needs fresh synchronized recordings with
separately localized callers, known arrival bounds, movement histories
and continuous coverage through the fifth mark.

## Verification

Codex wrote the [plan](https://github.com/venglov/whales2human/blob/01763b787727eef3be60514d4ebc5dabdd1ad852/experiments/fifth-uncertainty/plan.md),
then [both programs](https://github.com/venglov/whales2human/commit/59d730eebd1c4bae9018ff073019a4a9549af7ad)
before scoring. The [second calculation](../../experiments/fifth-uncertainty/check.py)
uses rational timestamps, full sorting and explicit interval endpoints.
It matched all 1,079 line pairs, warning and miss flags, and individual
losses to ten decimals. After scoring we added the pooled and rescue
summaries and independently enumerated rotations and recomputed the
width control. Both control means agree to ten decimals. No rule or
primary result changed. The bootstrap and other sensitivity checks use
the [main program](../../experiments/fifth-uncertainty/score.py) only.
One agent wrote both programs. This checks arithmetic on the same data.
