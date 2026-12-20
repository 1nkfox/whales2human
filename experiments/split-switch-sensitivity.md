# One prespecified sensitivity after the first score

The initial plan ([89bb342](https://github.com/storozhukkk/whales2human/commit/89bb342))
was scored with implementation 06b7efa. Only seven returns qualified, on three
dates, with zero split outcomes. The split exposure gave 0/2 versus 0/5,
equal-date Brier 0 versus 0, sign flip 8/8, and no movable rotation blocks.
This is inconclusive under the frozen support rule. Both split cues came
from one REC on April 29, 2014. None of the alternate tag substitutions
produced a split outcome. The strict rule and its score remain part of the
report.

## Change before the sensitivity score

The main bottleneck is conditioning on a regular preceding wearer opening:
753 of 793 within-file consecutive wearer starts fail that gate (865 starts
in all). Broaden
only the preceding wearer eligibility to any valid five-click opening with
all positive gaps. Test whether the incoming split opening predicts a split
next opening after controlling for the previous wearer's type. Add the
previous wearer's regular and split indicators to **both** forecast models;
also score the simple persistence forecast (predict a split next opening
exactly when the previous wearer opening was split). Keep the rest of the
original selection, source, time, fits, scoring, support and controls fixed.
Report the observed transition counts stratified by the preceding wearer
split status. Repeat the broadened analysis among non-split preceding
openings only (the switch question) without further threshold changes.

This is a sensitivity on the same development archive, motivated by the
small primary denominator. It tests a broader form-following hypothesis,
which includes repeated forms as well as switches. It cannot provide
independent confirmation. A failure to improve out-of-date forecasts or
survive the local rotation remains evidence against the specified model;
small same-date denominators remain inconclusive. No further search over
thresholds after scoring. If materially stronger evidence requires new
recordings, stop with the original and expanded results and precise next test.

## Post hoc check of the seven matches

The results at [d36fc40](https://github.com/storozhukkk/whales2human/commit/d36fc40)
are already known. The broader model gained .00116 overall but lost on both
dates with split cues. All seven matches came from March 2. Only that date
has mixed rotation blocks (19 returns in four blocks), so the planned
multi-date rotation of fitted forecasts remains unavailable.

As a descriptive check, count how many of those seven matches can actually
change under the planned rotations. Use the identical broader sample and
mixed blocks by REC, role and 200 ms span bin. Count split returns following
split cues. Rotate the ordered binary cue sequence through every offset in
each block independently, including zero. Keep all outcomes and histories
fixed. Report each block, the observed and mean counts, and the fraction of
offset combinations tying or beating the observed count. Verify the mean
by summing the product of the two split counts divided by block size.

If ordinary shifts match the alignment, the raw count gives little reason
to single out the immediately preceding cue. This uses no fitted model,
changes no eligibility rules and cannot alter the original verdict. One
date cannot establish cross-encounter forecasting or causal direction.

## Timing audit of excluded starts

At [1a9ef3c](https://github.com/storozhukkk/whales2human/commit/1a9ef3c)
we already know the scores, [W03](../discoveries/paired-starts.md) examples
and exclusion counts. Could the apparent switches be concentrated among
returns that had started before the cue was even complete? Audit the existing
exclusions retrospectively. This is a check on interpretation, with no new
forecast, fit, cutoff or change to the results above.

Keep both selections up to the timing check. For each, tabulate valid split
returns over valid returns by incoming form in three groups. Use those
starting at or before the fifth arrival, those in the next 250 ms, and the
original scored returns. List any invalid targets separately. Show the source
rows and signed margins for excluded split matches after regular openings.
Recount using decimal arrival times. Do not treat the groups as exchangeable
or pool them for inference. A negative margin contradicts waiting for click
five to **start** the return on correctly attributed direct paths. It cannot
rule out a response to earlier clicks or changes during the return itself.
