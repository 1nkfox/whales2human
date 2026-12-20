# T02 · Does rounding to a quarter cycle help time the next start?

**Retire this rounding rule.** It increased mean absolute error in
each of three samples and on 10 of 12 scored dates. The two wins were
day 085 (655 to 637 ms) and day 100 (447 to 345 ms, one window).
The broader question of [shared rhythm](../current/shared-rhythm.md)
remains open.

[Plan and prior exposure](../../experiments/phase-forecast-plan.md) ·
[Replay](../../experiments/README.md#t02-quarter-cycles) ·
[Return clock](../current/return-clock.md) ·
[Changes of lead](sustained-lead.md)

## What is known at the forecast time?

Use five alternating starts X0 Y0 X1 Y1 X2. X is one local non-wearer
role and Y the wearer. At X2, predict the delay to Y2 **conditional on
Y being the next eligible mark**. Require Y1 to have finished. X2 could
still be sounding when Y2 starts. All times are arrivals at one recorder.
Roles and quality screens are retrospective. The forecast uses only
start times available through X2. It does not predict who calls next.

Let P be Y1 minus Y0 and Q be X2 minus X1. Predict a start at Y1 plus
(P + Q)/2, floored at X2. Round the remaining delay to the nearest
multiple of Q/4, including zero, ties up. Compare on identical windows
against the continuous prediction and Y1 plus P with the same floor.
Repeating the previous lag Y1 minus X1 is an additional benchmark.

| Sample | Files / dates | Windows | Own period | Previous lag | Continuous | Rounded | Rounded minus continuous, dropping any one date |
|---|---:|---:|---:|---:|---:|---:|---:|
| S19A development | 15 / 6 | 54 | 437 | 462 | 374 | 513 | +76 to +170 |
| S19A later | 6 / 4 | 13 | 638 | 615 | 271 | 373 | +35 to +170 |
| S04 May | 10 / 2 | 23 | 486 | 373 | 422 | 503 | +13 to +149 |

Errors in ms, averaged within date then equally across dates. Windows
overlap. The ranges show date sensitivity, not confidence intervals.
Removing the busiest date gives 357 → 513, 315 → 350 and 362 → 374 ms.
In May the previous lag also beats the continuous forecast. Common
tempo and persistence could make a midpoint useful without either
animal following a signal.

## An apparent fit can disappear on the next turn

We noticed three starts close to one eighth in the previously studied
[two-tag episode](sustained-lead.md#two-receivers-and-a-failed-match)
on day 091. After excluding that entire date, rounding to eighths
instead of quarters still raised error from 374 to 431, 315 to 451
and 422 to 457 ms (54, 7 and 23 windows). This was exploratory.

Searching both directions turned up an unusually regular stretch on
sw061b00. Rows 788, 790 and 792 arrived at 87.823%, 87.826% and
87.850% of the time between the surrounding wearer starts. **Each
fraction needs the following start.** Row 794 was at 97.494%.

| Next wearer row | Observed delay | Continuous | Quarter | Eighth |
|---|---:|---:|---:|---:|
| 791 | 475 | 1085 | 1009 | 1009 |
| 793 | 528 | 280 | 0 | 537 |
| 795 | 96 | 571 | 1066 | 533 |

The eighth forecast missed by only 9 ms at 793 and by 437 ms at 795.
These selected cases belong to the development sample. No inference
about the prevalence or significance of tight runs follows from them.

## Coverage and limits

Use the [S19A retagging](../../SOURCES.md#s19a-retagged-deployment)
by Assayag, Gero, Paradise and Diamant from the Dominica Sperm Whale
Project and the [S04 worksheets](../../SOURCES.md#s04-may-recordings)
by Gubnitsky et al. All dates had been examined. Use one S19A tag per
date, screening conflicting wearer assignments against all tags first.
Development tags follow the [launch dates](../../experiments/README.md#which-recordings-count).
On each remaining date take the tag with the most binary focal labels,
breaking ties by tag name. S04 uses the 27 launch sheets, excluding
overlapping views. The May non-wearer category can pool several animals.

| Selection, in order | Development | Later | May |
|---|---:|---:|---:|
| Five consecutive alternating role labels | 160 | 41 | 44 |
| Exclude mark or bout conflicts | 26 | 10 | 4 |
| Exclude bad links or possible copies | 14 | 5 | 8 |
| Y1 still underway at X2 | 47 | 7 | 4 |
| File ends | 2 | 1 | 0 |
| Next mark or link fails screens | 7 | 2 | 1 |
| Another role next | 10 | 3 | 4 |
| Scored | 54 | 13 | 23 |

No scored window on 119, 103, 133 or 134. Missing annotations cannot
establish silence. Screen possible copies by interval agreement.
Echoes, uncertain labels, movement and path delays remain possible.
No localization or proof of hearing. These observations cannot identify
a message, response or common clock. Test a history-only forecast on
new encounters with localized speakers and documented coverage before
drawing conclusions about coordination.
