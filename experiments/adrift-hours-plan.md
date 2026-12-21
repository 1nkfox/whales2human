# Does an hour with slow clicks predict a break in regular clicking?

@vezmenov with OpenAI Codex. Exploratory extension of
[#397](https://github.com/DenisSergeevitch/whales2human/pull/397).
Use a new survey and an explicitly different distinction. In the
Gulf those were size classes derived from cadence. Here trained
analysts logged slow clicks opportunistically and annotated
regular encounters. A is the slow signal, B the regular one on
the same drifter. They could come from the same whale. Without
separate sources even a win concerns a second acoustic label only.

## Before scoring

Use Rankin et al. (2024), [Adrift](https://github.com/SAEL-SWFSC/Adrift/tree/b2a26508f8e19e3606fb503770e9b51c05ca07d9/data/Pm)
(CC0), pmBin_adrift.rdata, ADRIFT_pmLogs.rds and PmMasking.rds.
The [methods](https://github.com/SAEL-SWFSC/adrift-analysis-methods/blob/20289ec09eab77460df9c8684fe8fb927c549181/content/ToothedWhales/SpermWhales-Detection.qmd)
use 5 s averages and a 30 min encounter rule. The annotations are
retrospective. Hours with no label do not imply silence. Original
positions are unnecessary. I have seen the separate totals, a
few sample rows, times for 11 slow annotations (six drifters,
six dates, 2021–23), 905 regular and eight slow hourly positives.
The stacked table suggests five shared hours by subtraction.
I have yet to check which hours, their order, effort or outcomes.
The PASCAL and CCES studies #279 and #285 used different deployments
in the same compendium. No raw audio for this survey used.

Use the end of UTC hour H with a regular mark as issue. Predict
that H+1 has **no logged regular mark**. Require H−1, H and H+1
consecutive, both hourly tables in agreement on effort, full
effort throughout, and no contact with a logged masking interval
(positive overlap only). Do not fill missing hours. Use paired
single-category tables, one row per drifter and hour per table.
If A is logged in H, add .10 to dropout probability capped at one.
All exposed hours count. Also report first per deployment. Shared
activity may explain persistence. Estimate the baseline by whether
B was present at H−1 and UTC half-day at H, add one event and one
nonevent per cell. Train on drifters with no slow mark anywhere,
excluding entire UTC dates touched by the test triples. Test on
the six slow drifters without fitting to their outcomes. Show the
B-only baseline (no half-day) and subtracting .10 instead.

## Try to refute the sequence

Score Brier loss per warned hour and over all eligible test hours.
Require four different warned deployments, saving ≥.01 over both
baselines when warned, positive savings after omitting any one
deployment and upper tail ≤.05 across 999 within-drifter circular
shifts of A over full valid hours (seed 397). With less coverage
report an inconclusive transfer. With coverage and no improvement
retire the direction. Also try time reversal. Compare regular
detections at H−1, given H, using H+1 in the baseline.

Investigate the five potential shared hours before interpreting
any response. Rebuild the hourly labels from event intervals and
compare with the release. Check A and B overlap in seconds inside
the hour, B already under way at the first A onset, and whether
B's endpoint precedes A. Report an aligned case only if B begins
before A by ≥5 s and continues ≥5 s into A. Challenge with
endpoints moved inward by 5 s. Where H+1 has B, distinguish an
interval carried across the boundary from a fresh regular start.
A continuous encounter interval is never proof of continuous
clicking. An independent calculation should recover the scored
hours and risks. Pin inputs and give commands and counts.
