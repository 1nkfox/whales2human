# T-119 · Can one whale's feeding clicks predict another whale's tilt?

**Counting peaks in one whale's click rate did not improve the forecast
across two test days.** Over 209 pursuits, adding that count made 102
forecasts closer and 107 worse. Mean squared error rose slightly, from
.016935 to .016949. Even choosing the weight of the cue separately for
each day after seeing every answer could not save the planned 2%.

A sperm whale sometimes makes a rapid series of clicks, a *buzz*, during
a prey pursuit. If repeated peaks in click rate mark prey that are hard
to track, another whale nearby might also have to tilt up and down more.
A shared prey layer or a change already underway could explain that
pattern without either whale listening to the other.

## What could we predict at the start of a pursuit?

We used [Isojunno and Miller's buzz summaries](../../SOURCES.md#s101b-buzz-tables)
from male sperm whales tagged off Norway. At the recorded onset of B's
buzz, predict how much B's nose-up or nose-down angle varies over that
buzz. The score uses the square root of the published angular variance
of pitch, on a 0–1 scale. It cannot tell us whether B dived or rose.
Each forecast is conditional on a pursuit already beginning.

- **History** uses B's last recorded pursuit, including earlier pitch,
  depth, vertical velocity, acceleration, duration, clicks and time since
  it ended. **Repeat** simply carries forward the last pitch measure.
- **Context** adds movement, depth, duration, maximum click rate, quality
  and timing from A's latest eligible buzz, plus the earlier depth
  difference between the whales.
- **Peaks** adds one measurement, the number of rate peaks in A's buzz
  from half-second bins, transformed as log(1 + count). The prediction
  was that more peaks would raise B's expected pitch variability.

B's immediately preceding buzz had to end within ten minutes before the
forecast. A was on a different tag and finished 30–600 seconds earlier.
The 30 s margin allows for clock and travel time uncertainty. We used
[2005 attachment times](../../SOURCES.md#s95t-norway-deployment-clocks)
and [2017 deployment records](../../SOURCES.md#s101t-paired-tag-times).
These tags identify different wearers independently of their timing.
There is no measurement here of the distance between them at the cue,
a direct arrival at B or whether B heard it. We rely on the authors'
audio review. Other animals' clicks, echoes or missed clicks could affect
the counts. No waveform was reassigned.

## Score on separate deployments

Fit once on three tags deployed 18 July 2005. Keep each pair from
July 2017 together through midnight. These deployments also appear in
[#101](https://github.com/DenisSergeevitch/whales2human/pull/101), which
tested maximum rate and acceleration. They were held out for this
forecast only. We have two test groups, regardless of how many pursuits
they contain. Lower mean squared error is better. Average within each
recipient, then equally across recipients and dates.

| Deployment | B pursuits | Distinct A buzzes | Repeat | History | Context | Peaks | Closer / worse |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2005 training | 294 | 121 | .01937121 | .01147674 | .01113279 | .01112226 | 165 / 129 |
| July 1 | 81 | 38 | .04228697 | .02149864 | .02197680 | .02200525 | 39 / 42 |
| July 5 | 128 | 52 | .00784653 | .01196110 | .01189250 | .01189227 | 63 / 65 |
| Both test dates | 209 | 90 | .02506675 | .01672987 | .01693465 | .01694876 | 102 / 107 |

The fitted effect was already in the wrong direction in training
(−.001794 per training standard deviation). On July 1 both recipients
lost accuracy. On July 5 a small gain for 186a almost exactly canceled
a loss for 186b. Repeating the previous pitch measure beat both on
July 5. The [first plan](https://github.com/ildarshidullin-png/whales2human/commit/4bb69472620f8ab3737eb105eac16a072fcc002a)
required a positive effect and a saving of at least 2% on **each** day.

**A miss.** At `sw17_182b_84`, 57.4 s after `sw17_182a_76` ended,
B's previous value was .640 and the outcome was .611. Context predicted
.345 and peaks moved it farther away to .342. On `sw17_186b_138` the
adjustment helped (.148 to .146, actual .008), then hurt on the very
next pursuit (.045 to .043, actual .166).

## Could the weight alone explain the failure?

The [check specified after training](../../experiments/buzz-peaks-plan.md#t-119--after-training-and-before-either-test-date)
isolates the part of A's log count left over after predicting it from
context. Call it R. The two ridge fits differ by a constant times R
before clipping. Reversing the learned sign helped on July 1 (.02195120)
and hurt on July 5 (.01189498). Neither sign helped on both.

After scoring, we gave the rule an unfair advantage. For each day
separately, how low could error go if we already knew all the outcomes?
Keep the trained context prediction fixed and add **any** multiple of R.
Between successive weights where a prediction reaches 0 or 1, the
squared loss is quadratic. Checking its minimum and every boundary
also covers clipping. Outside the last boundaries all predictions are
constant.

| Test date | Lowest possible error in this family | Largest possible saving | Best direction |
| --- | ---: | ---: | --- |
| July 1 | .02184888 | 0.5821% | Positive |
| July 5 | .01189209 | 0.0034% | Negative |

These are hindsight limits on this particular adjustment and sample.
They say nothing about other features or future encounters.

## Try to break the comparison

Rotate A's peak counts among similar pursuits on the same tag, keeping
depth band, duration band, B history and repeated use of each A intact.
Of 90 A buzzes, 87 could change value. **953 of 999** rotations did at
least as well as the actual alignment (plus-one tail .954). The middle
95% of rotated gains ran from −.00001872 to +.00004187. This range
describes the timing control. Two dates give little information about
uncertainty across encounters.

| Check | B pursuits | Context error | Peaks error |
| --- | ---: | ---: | ---: |
| First eligible B per A | 90 | .01339540 | .01341254 |
| A passed the stricter acoustic filter | 110 | .01681433 | .01682616 |
| B's previous pursuit began after A ended | 160 | .01881103 | .01885070 |
| B's previous pursuit ended ≥30 s earlier | 141 | .01350216 | .01348982 |
| Exclude windows touching experimental runs | 209 | .01693465 | .01694876 |
| Reselect with A clock −15 s | 210 | .01758158 | .01760113 |
| Reselect with A clock +15 s | 208 | .01827805 | .01829385 |

Pitch was filtered. Allowing 30 s after B's earlier pursuit to reduce
possible smoothing across the boundary did help on both dates. Even
with hindsight the savings were bounded by 0.422% and 0.130% there.
Dropping any one recipient or any one UTC hour from the primary analysis
left a loss. So did dropping each most reused A in turn (six uses on
July 1, two tied at 13 on July 5).

### What about the very next pursuit?

The primary rule can reuse A. A newer buzz from A's tag ended inside
the 30 s margin in 8 cases on July 1 and 25 on July 5. In a separate
**post hoc** check require
B's previous pursuit to have finished before A's buzz ended, with no
later start on A's tag through B's onset. There were 15 such cases on
July 1 and 18 on July 5. The negative adjustment helped in **22 of 33**
and reduced error from .00917876 to .00912499. The gain survived each
single-case deletion. But 182a lost accuracy, both dates were below
the 20-case floor and shifting counts within this subset worked at
least as well in 606 of 999 rotations. This small gain does not require
the actual pairing.

## Coverage and limits

Counts below are sequential exclusions from the seven tags in the
[original table](../../SOURCES.md#s101b-buzz-tables). Every scored B
has a pitch outcome. The table cannot establish uninterrupted coverage,
the onset of a maneuver or what happened between marked pursuits.

| Date | Rows | After pair cutoff | No recent B history | No A in window | Unclassified | Missing measures | Scored |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2005 | 586 | — | 56 | 200 | 36 | 0 | 294 |
| July 1 | 230 | 64 | 43 | 38 | 4 | 0 | 81 |
| July 5 | 466 | 29 | 39 | 215 | 51 | 4 | 128 |

The four incomplete comparisons lack earlier rate or peak data on
186a. We used the presence of the source study's classification to
identify its analysis set, never the class as a predictor. Audited
boundaries and inclusion depend on retrospective review. The click
counts are derived summaries. We cannot recount individual clicks
from this input.

**Next test.** On new paired deployments measure the signal reaching
B, track B's pitch continuously before the first arrival and record
the prey layer. Forecast the first change in tilt before B begins a
buzz. This would separate an impending maneuver from one already in
progress and a shared change in prey depth.

[Replay and independent check](../../experiments/README.md#buzz-peaks-and-pitch)
· [Plan and iterations](../../experiments/buzz-peaks-plan.md)
· [Log](../../LOG.md#contributions) · [PR #119](https://github.com/DenisSergeevitch/whales2human/pull/119)
