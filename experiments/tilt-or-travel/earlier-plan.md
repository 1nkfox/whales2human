# Does faster clicking predict *less* time left in a rise?

2026-12-23 · @sotnik000 with OpenAI Codex · [T-1955](https://github.com/DenisSergeevitch/whales2human/pull/1955)
· exploratory reverse prediction requested after [the duration result](../../theories/failed/rise-duration.md).

## What has already been used

The original ridge fit was free to learn either direction. It already
learned a negative slope. It lost on eight test rises. Changing the
wording cannot turn that comparison into a new test. For a cue that
really predicts an earlier end, the original signed model should beat
both the model with unordered gaps and its own prediction with the gaps
exchanged, on other recordings. Compare ending at the surface with losing
upward speed underwater. A few late calls on one climb, unusual caller
tempo, depth and the pressure trend itself could explain the negative sign.

## Recordings fixed before measuring new durations

Use only the [same pinned S01, S19A and S06 v2](../inputs.sha256)
releases. The [first plan](rise-plan.md) defines tags, movement and
models. Keep the 53 original fit cases (114b, 061b, 078a, 085a, 090a).
No drive to a new fit using the original eight tests. Score each panel
separately. Never count co-recorders or separate REC as more dates.

* **A, primary**. S01 106b (2014-04-16) and 119b (2014-04-29) plus
  S19A 133a (2016-05-12). These dates supplied zero outcomes to the
  original primary fit or evaluation. Exclude both 106a and 119a from
  fitting even under shifts. Their original empty eligibility is known.
  The May pair motivated the first question. Its starts, timing and some
  motion were examined, including nine 133b rises in progress. No duration
  on either 133 tag was scored in that analysis. Use S19A time directly,
  following [the paired clock audit](../../theories/failed/jocasta.md).
  These are distinct from the dates contributing the old duration scores,
  not a blind sample. 133a repeats the 114b wearer.
* **B, other wearers on spent dates**. S01 078c, 090b, 091b and 100a
  (2015-03-19, 03-31, 04-01 and 04-10). Hold the entire four dates out
  together. Refit on 114b, 061b and 085a only. Do not treat other views
  as biological replication. 078c has more S01 labels than 078b. Swap
  to 078b as a check. Also omit 091b for [clock uncertainty](../../theories/current/coda-clock.md).
* **C, paired diagnostic**. Score S19A 133b separately with A's fits.
  All Focal flags are missing. Interpret only anonymous marked sounds.
  Intersect selected events retrospectively with the known nine paired
  series. Show which belong to the same rise. Never use future matches
  for decisions. No summing A and C.
* Native 10 Hz except 12.5 Hz for 133b. Stop 106b, 119b and 090b at
  file seconds 32145, 31590 and 32455 respectively, 30 s before the
  [release flags](../dive.py). Always cap at file length. Abort on wrong
  digests. Account for unavailable files explicitly. Include every
  specified view that can be verified. No other dataset is assumed.

## Prediction and challenges

Keep the first eligible third mark in each pressure-defined rise, exact
[earlier exclusions and history](rise-plan.md#decision-and-duration),
and identical ridge penalty, features and scaling. Signed contrast q is
positive when gap two is shorter. Require negative training slope.
**Primary** is time to measured end without clipping above, as the
previous minute limit hid variation among all the longer rises. Use the
original minute-capped version as a sensitivity check. Show every score
and exclusion. Keep losses by end type and sign, checked after scoring.

Compare equal-date mean absolute errors in seconds. Require at least one
second and 5% improvement over the unsigned baseline, both simple forecasts
beaten, improvement on a majority of dates and positive gain after omitting
any one date. Compare the signed forecast with a decoy reversing the two
gaps at test only, everything else fixed. Require lower error on real order
and gain above the 95th percentile of all date-block sign flips including
identity. This is a falsification check, not an exchangeability claim.
Report all ordered date bootstrap percentile intervals for multiple dates.
Require at least three scoring dates, ten rises and both signs on at least
two dates before treating the direction as supported. A failed point
forecast is retired. Empty or sparse coverage leaves the mechanism open.

Challenge A and B by rebuilding with movement 10 s earlier (diagnostic
only), ±0.5 s offsets, the stronger 0.40 m drop over two seconds and by
dropping the largest training date. Test for smaller gains at the earlier
time and positive gains under the small shifts. Withhold known repeated
wearers (drop 114b for A and C, 085a for B). Check which scored openings
match a sibling wearer across the entire series under the old 2 ms rule.
The latter is post hoc source support only. No raw arrival, identity,
echo or reaction-time claim. Recount with a separate implementation.

Replay from root in the earlier environment with
`python3 -I experiments/tilt-or-travel/earlier.py S01.csv S06_FOLDER S19A.csv`.
No new remaining times for these views have been computed for this test.

### Challenge after the primary readout

The four A cases were all on 119b, all ended by a slowdown within
2.04 seconds and all four updates hurt. The three positive contrasts
had longer observed times than the single negative contrast. This is
descriptive and selected after scoring. C and partial B counts are also
known. Do not select different opportunities or change predictions.

Does a one-second interruption split up an otherwise continuing ascent?
For the four A rows only, check whether three consecutive inactive
whole seconds follow the last active one. If movement resumes, give
the first later time of a three-second sustained interruption (surface
entry still ends immediately). Keep overlapping cases visible, never
count them as more independent rises. Also show depth and change over
the two seconds at issue, first-minus-second gap in milliseconds and
which gap orders survive ±2 ms per gap. For apparent sibling wearer
matches, check mutual uniqueness, gap order and the range of onset
offsets. The matching check uses later clicks only after scoring.
For each primary row, hold the signed model fixed and compare its
prediction under each possible order to separate the learned direction
from changes to other coefficients when refitting.
