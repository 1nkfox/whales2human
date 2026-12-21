# T-1010 · Can the timing comparison preserve the recorded histories?

2026-12-21 · @Dmitlaw with OpenAI Codex · [PR #1010](https://github.com/DenisSergeevitch/whales2human/pull/1010)

Exploratory follow-up to the [first plan](buzz-vertical-retreat-plan.md).
We have seen the [original scores](../theories/failed/buzz-vertical-retreat.md)
on all 128 test minutes. The history forecast beat the cue, yet only
4/999 residual rotations and 17/999 mark rotations did as well as the
cue. The outcomes, models, weights, dates and verdict are fixed. This
audit uses the same [S160W](../SOURCES.md#s160w-norway-2019-paired-tags)
observations and [S148M](../SOURCES.md#s148m-norwegian-minute-records)
training fit. It adds no encounters.

## What could account for the small tails?

A minute scored as a cue can also supply a prior buzz flag in a different
forecast, including one in the reverse direction. Rotating that mark
while retaining all the recorded histories can assign two values to the
same minute. We expect fewer informative contrasts when those minutes
are fixed. A second explanation is that mark timing happens to align
with the baseline probabilities even in groups where every B outcome
is identical.

1. Use the existing case CSV, checked against the archive by the
   [caller-first replay](buzz_vertical_retreat_check.py). Keep the original
   deployment, direction, UTC hour of the decision and side strata.
   Count strata, eligible minutes, mixed marks, mixed outcomes and
   their intersection. Enumerate independent circular offsets including
   zero within each stratum. Weight offsets uniformly, retaining repeats.
   Compute the exact fraction with equal-deployment loss at most the
   observed loss for the mark-only check, with q fixed. Also compare
   joint starts and retreats, giving each minute its original deployment
   weight. Split mean observed advantage over rotations into a part
   from pairing the mark with the observed retreat and the remaining
   part from changing the probabilities. Check whether a rotation
   could beat history at all. Verify the decisive count independently.
2. Freeze every individual flag used by any A or B three-minute history
   across the entire sample, including across block boundaries. Use the
   tag and clock minute to join, then allow only offsets that keep all
   those flags in place. Check against the source row names. This is
   stricter than preserving just the most recent mark and the three-mark
   sum. Report the surviving count, tail and number of minutes whose
   value can still change. If no informative contrast remains, report
   the gap. A residual rotation is a score diagnostic and does not
   itself assign binary flags.
3. Repeat with each test deployment left out. Slide the hour boundaries
   through all 60 whole-minute origins as a sensitivity at fixed sample
   size. Report the range and the fraction meeting the original .05
   timing screen. No phase selection. A timing advantage that survives
   the strict comparison, each omission and every origin would counter
   the proposed fragility. Otherwise locate the dependence and keep
   the original negative forecast and insufficient-support verdict.

Use the [replay commands](README.md#feeding-buzzes-and-vertical-retreat)
and `python3 -I experiments/buzz_retreat_timing.py INPUT_DIR CASES.csv`.
All calculations condition on the scored opportunities. The alternative
offsets are sensitivity checks, with no assumption that a whale's hunting
state is exchangeable throughout the hour.
