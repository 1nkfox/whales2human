# T02 · Do two sonar trains make room on a new recording?

@vezmenov · [shared rhythm](../theories/current/shared-rhythm.md) · 2026-12-20

Try [the Pacific avoidance prediction](../theories/current/pacific-arrival.md)
on a new date and a different instrument. [#74](https://github.com/DenisSergeevitch/whales2human/pull/74)
tested attraction toward a period, independent of phase.
[#185](https://github.com/DenisSergeevitch/whales2human/pull/185) checked
track assignment with interpolated positions. Here there is no position
table. Look for an acoustic invariant before comparing clocks.

## Before measuring the sound

Le Gall, Ponchart and Menut, [SEANOE 107662](https://doi.org/10.17882/107662),
R/V L'Atalante off Guadeloupe, 9 March 2025, CC BY 4.0. Read metadata,
archive size and ZIP index (241 minute files) only. Take every tenth
minute from 12:30 through 16:30 UTC inclusive. One day and potentially
one group, no tuning across clips or independent groups. Exploratory
feasibility test. The record mentions visual sperm whales plus other
marine mammals and vessel trials. Neither species nor number of sources
is guaranteed in any clip.

## Precondition

At 40 m receiver depth a flat surface at 1500 m/s permits at most
53.33 ms excess delay for a surface path by the triangle inequality.
Seek a weaker polarity-reversed copy at 12–54 ms, allowing sound speed
and depth uncertainty. Use a short bandpassed waveform and a normalized
match ≥.65. Test for consistency over four pulses with a lag span ≤1 ms
and no shared arrivals. Reject competing matches or earlier paths.
Require A and B lag ranges separated by ≥4 ms and reject nearly fixed
time offsets between trains. This is a receiver test. Distinct delays
can also arise from different paths of one source. Check same polarity,
implausibly long delays, planted copies and false positives. Do not infer
identities from an internal pulse or from rhythm. Commit the detector and
controls before counting real pairs. No near-collision selection in the
source assignment. If it fails, report where and a waveform check.

## Forecast if separation succeeds

At B's fourth pulse plus 60 ms, use the median of B's last three gaps
and project A by its median. Both histories must have gaps .35–1.5 s
within 15% of their own median. Use the most recent A ending at or
before B and less than one A period old. Predict the next assigned
B pulse through two seconds. If the projections are 10–100 ms apart,
move B's prediction 10 ms **away** from A. Repeat with the last B
gap alone, moving toward A, and moving away from a half-cycle-shifted A
as a decoy on the same cases. No fit. Exclude ambiguous or missing
returns from error, count them separately. Unequal masking near a
collision or a change already under way could mimic avoidance.
Check without A ending within 100 ms of B and exclude B already
changing in the forecast direction. No inference of hearing or silence.

Require ≥10 scored near approaches across ≥3 minutes and more
opportunities than in each false-path control. Require ≥1 ms reduction
in mean absolute error against both own forecasts and a win over both
direction controls, still positive vs own after dropping any minute.
Otherwise fail the update for this recording or report insufficient
coverage. Report the full funnel, errors by minute, decisive examples
and leave-minute-out range when defined. Recount from source samples
independently. No biological replication from a single hydrophone.
