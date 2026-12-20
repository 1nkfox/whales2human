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
