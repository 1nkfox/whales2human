# Do closely following trains open a little more space?

@vezmenov · [T02](../theories/current/shared-rhythm.md) · 2026-12-20

If a regular train B arrives just behind another A at a receiver,
does B wait slightly longer for its next pulse? A next gap that
lengthens could increase separation. Main rivals are ordinary B
drift, shared activity, a hidden pulse and a delay specific to this
receiver. Even accurate prediction at a buoy need not imply a
response. Compare the arrival order on separate buoys.

Unlike [#55](https://github.com/DenisSergeevitch/whales2human/pull/55)
use the spacing just **observed** rather than a projected collision.
Unlike [#29](https://github.com/DenisSergeevitch/whales2human/pull/29)
or [#70](https://github.com/DenisSergeevitch/whales2human/pull/70),
test lead, not changes in speed or level. Check the timing constraint
in [F01](../theories/failed/rapid-invitation.md#norway)
and [#68](https://github.com/DenisSergeevitch/whales2human/pull/68).

## Split before scoring

Develop on 19 December 2023 using [Mine et al., Norway](https://doi.org/10.5281/zenodo.24194869)
and [S09](../SOURCES.md#s09-whalesonic). Use the four-channel
annotated clip, channel B as reference. 527 human sperm whale marks
in task 1, all identities unknown. The authors use regularity among
their criteria. Report both marked and automated opportunities.
Check independent task 2 annotations where possible. Their supplied
time range starts around 22:17 UTC despite the filename. The header
suggests 100 kHz rather than the stated 102.4. Check against S09.
I have inspected metadata, headers, first marks and counts. The
same date has prior pulse work in #70 on bottom recorders, partly
overlapping, and a different 20 s buoy excerpt around 22:09. No
new audio or lead forecasts screened before this plan.

Use S09 synchronized Tetra-Top channels B, C and D for the first
180 seconds of each file below, time measured from the published
HDF5 start. Select from descriptions mentioning sperm whales. These
are other dates, not guaranteed different animals. Earlier F01
windows unspecified. Separate first six dates from three additional
days with prior work on other periods in #29. No replacements.
Keep each date together. Missing channels mean no forecast.

- 2023-11-30 04:00:37, 12-03 02:12:21, 12-11 22:17:30,
  12-14 01:07:10, 12-28 17:08:10, 2024-01-08 16:57:00.
- 2023-12-15 23:43:30, 2024-01-01 19:25:53 and
  2024-01-11 08:00:48 (use seconds 7200–7380 here).
- Also test the next five minutes of the 19 December HDF5 starting
  at elapsed second 1600 as a **same-day** sensitivity. Never pool
  it with new dates.

## Prediction

Assign peaks to paths using repeated inter-buoy delays, irrespective
of synchrony or changes in timing between trains. Require three
consecutive regular intervals for B and at least two for A. Check
ambiguity, repeated offsets, alternative arrivals and physically
possible delays. Fix the detector, exact tolerances and ambiguity
policy after inspecting development, before any forecast scores.
Do not score reserved windows during development.

At B plus 300 ms, predict its next independently matched recorded
gap conditional on a return after that time and by 1.8 s. Only
use marks available by prediction time for the forecast. One
forecast per B, using the most recent other regular train whose last
pulse led B by 10–500 ms at the reference. Baseline is B's three-gap
median. If the lead was ≤150 ms add 10 ms. Also compare subtraction,
the last B gap, half the latest deviation added, the same addition
for all leads and a control using A's prior gap to project where its
**previous** pulse fell relative to B's previous pulse. Contrast
leads of 10–150 and >150–500 ms. Exclude ambiguous continuations.
No detected return is missing, never silence.

Primary score is absolute error in ms on all paired trials, average
by date then equally over dates. Separately report short-lead trials,
dates, control scores, signed deviations, misses and abstentions.
Rotate short-lead flags within date in event order (999 random shifts
including zero, seed 87). Report add-one upper tail versus actual
savings, deleting each date and requiring the closer pair's order
on all three receivers. Reverse order on a different buoy would
exclude an acoustic response of B's *anchor* to A under direct
propagation. It need not exclude a later change in B's next interval.
Also check a fourth buoy where available and paired histories against
shifting one receiver by one second.

Require at least 30 scored close cases across at least three new
dates, at least three per such date, a positive development gain,
≥1 ms mean gain overall on those first six dates, beating the other
comparisons, tail ≤.05, positive after each date deletion and with
consistent order. Nonpositive gain on adequate new support fails.
Other misses inconclusive. No individual identity, species or hearing
follows from a matched path alone. Seek independently localized
sources at known ranges for a stronger test.
