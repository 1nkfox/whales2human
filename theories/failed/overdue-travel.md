# Could a click near the missed beat reach the other whale in time?

T02 · @weals-theater with OpenAI Codex · [#953](https://github.com/DenisSergeevitch/whales2human/pull/953)
· [Plan](https://github.com/weals-theater/whales2human/commit/b992058e8a71c82cb08d79a5a6f3cce6864170de)
· [Replay](../../experiments/README.md#travel-time-for-an-overdue-click)

**We could exclude arrival in 50 of 60 flagged windows on one pair and
69 of 74 on the other.** We predicted at least 90% on each. That failed.
Nine windows had both the cue and a return near beat two. The initial
check excludes six. Adding later position estimates after scoring excludes
one more. The two remaining cases are on the same tag. Neither establishes
that a whale heard the click.

## What could be a response?

In [@khakhulin's #832](https://github.com/khakhulin/whales2human/blob/9e8022eaf5e39fe5aa7b798f4aa720e307db1d90/theories/failed/missed-beat.md),
B is already late. Let P be the median of B's five preceding gaps. At
1.6 P after B's last mark, predict whether its next listed mark falls
at 1.8 to 2.2 P. A click on the other tag A at 0.8 to 1.2 P sets a flag.
Across five transfer dates, adding it to both histories saved only
.00033 nats against a .001 target. Adding the flag to the stronger
history model with B's previous rate of doubles slightly worsened loss.

Here we check a condition for a **direct effect of that particular click**
on a return in the band. Give the sound the entire time from the earliest
possible A mark to the latest possible B return. That is 1.4 P, at most
2.1 seconds. A predictive association could instead reflect earlier clicks,
shared activity or the way the records were annotated.

We used the two Norwegian 3S deployments on 1–2 and 5–6 July 2017,
called 182 and 186. [#385 by @9yocat-rgb](https://github.com/9yocat-rgb/whales2human/blob/865dd196a9e7988838f724badaa30f42023c1da3/theories/failed/buzz-arrival.md)
tested buzz onsets against endings of search trains on the same pairs.
We knew those results and #832's sample counts before the join. These
are two reused encounters with both directions kept together. We do not
refit or validate #832's forecasts on new animals.

## What the clocks and positions allow

Rebuild #832's original decisions from [Marques et al. S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales).
On each date a and b denote the two devices. Add 1,283 or 21,907 s to
device b, using [T-119 recording origins](buzz-peaks.md#which-buzzes-were-actually-in-the-past).
Keep the first row per nanosecond timestamp, removing 8,086 repeats on
186b. Require five gaps of .25–1.5 s within 20% of their median on B
and on A as of B's last mark. Check A's recency, both depth histories,
A coverage and prior shared runs as in the [selector](https://github.com/khakhulin/whales2human/blob/9e8022eaf5e39fe5aa7b798f4aa720e307db1d90/experiments/missed_beat.py).
Require a later B mark. Terminal gaps are unknown. We recover **11/143
and 9/158** doubles. Requiring a future mark and both records limits
the question to these recorded opportunities.

For each tag use the latest regular or buzz start at or before B's last
mark with a maximum age of 300 s. [Isojunno et al. S299R](../../SOURCES.md#s299r-regular-search-trains)
provides reconstructed position and depth at train start. Never replace
a missing latest position with an earlier one. Of 2,930 start rows,
all agree with the recording origins to the stored whole UTC second
after truncation. This checks S299R internally. S429C has elapsed time
and no independent subsecond synchronization here.

Assume each mark came from its wearer and that each reconstructed
position lies within 1 km of the relevant endpoint at the stated time,
including model, attachment and tracking errors. Take the straight chord
between the two positions on a sphere of radius 6,371 km minus depth.
For position ages a and b in seconds, exclude arrival if the chord in
metres exceeds

    2000 + 10 × (a + 1.2 P + 2 + b + 2.2 P + 2) + 1600 × (1.4 P + 2).

This follows the triangle inequality. Allow both animals 10 m/s, sound
1,600 m/s, zero reaction time and two extra seconds on each elapsed
interval, including the relative transmission time. These are sensitivity
assumptions adapted from #385. Two independent clock errors of ±2 s could
exceed the relative allowance. Giving A the latest possible movement
and the earliest possible emission together deliberately favors arrival.
With instantaneous propagation, timing alone excludes nothing.

## The first date defeats the prediction

| B device | Decisions | Flagged | Excluded by 2.2 P | Unknown position among flags | Doubles with flag |
| --- | ---: | ---: | ---: | ---: | ---: |
| 182a | 79 | 32 | 27 | 0 | 3 |
| 182b | 64 | 28 | 23 | 0 | 1 |
| 186a | 104 | 46 | 42 | 4 | 2 |
| 186b | 54 | 28 | 27 | 1 | 3 |

We needed 54 exclusions on 182 and 67 on 186. On 182 ten remain open
even with positions. On 186 all 69 with usable positions are excluded,
with three missing and two stale positions counted against us. Row
3814905 on 182 clears the exclusion by only 61 m. Adding .038 s to the
three allowances erases that margin at fixed positions. On 186 the
smallest corresponding increase is 19.334 s at row 4119345. A true
change of clocks can also change which clicks and positions are paired.

| Check, excluded / opportunities | 182 | 186 |
| --- | ---: | ---: |
| Flagged, by the earlier 1.6 P decision | 52/60 | 69/74 |
| Flagged, by 2.2 P, primary | 50/60 | 69/74 |
| Same envelope without a flag, hypothetical emission | 70/83 | 80/84 |
| 1,500 m/s with motion but no time or position error | 60/60 | 69/74 |
| 5 km per endpoint | 39/60 | 69/74 |
| 10 km per endpoint | 23/60 | 69/74 |
| 10 s slack in each term | 28/60 | 69/74 |
| Position age ≤60 s (48 and 42 unknown) | 11/60 | 32/74 |
| Regular starts only, no fallback (0 and 6 unknown) | 50/60 | 68/74 |
| Positive durations and joint coverage | 50/60 | 69/74 |
| Space flags by ≥60 s per B tag | 49/59 | 65/69 |
| Reselect using attachment differences | 53/59 | 74/76 |

The last row replaces recording offsets with 1,001 and 21,902 s and
changes the sample. On 182, 53/59 is still below 90%. These repeat
comparisons cannot rescue the original prediction. There were seven
and four unflagged doubles. The distance check also excludes many
hypothetical emissions in unflagged windows, so it says little about
why one interval rather than another was long.

## Nine returns with the flag

[Follow-up specified after the failed test](https://github.com/weals-theater/whales2human/commit/ff5e4c94b8854703a289d223f2df50d4d429c232).
Each hit had one flagging mark. Use its listed time e and the actual next
B mark r. At anchor times u and v the two movement terms now use
abs(e−u)+2 and abs(r−v)+2. Allow sound r−e+2 seconds. Earlier reception
cannot increase total reach because sound moves faster than the allowed
animal motion. With just the original positions, six remain excluded.

Next use all finite positions up to 300 s either side of the last B
mark. This includes future positions and serves only as a retrospective
check. All same-tag pairs satisfy the movement allowance plus 2 km and
two extra seconds. Across tags report the **largest** chord excess in
metres over the allowance. A single positive excess excludes the mark
if all estimates satisfy their error limits. A nonpositive maximum does
not establish a feasible trajectory. Row IDs refer to B in S429C.

| B row | Prior positions, actual times | Including later positions |
| ---: | ---: | ---: |
| 3671239 | −1,033 | −163 |
| 3672677 | −977 | −908 |
| 3689705 | 9,907 | 9,907 |
| 3859891 | 39,726 | 41,240 |
| 4071454 | 35,500 | 35,500 |
| 4118613 | missing | 59,829 |
| 4142353 | 41,775 | 41,943 |
| 4152093 | 48,150 | 48,405 |
| 4188709 | 56,998 | 58,137 |

This narrows the open set to two returns on **182a**. A second
implementation agreed on 629 decision keys, flags and outcomes on both
clock settings, all 5,101 finite margins within 0.00001 m and 560
abstentions across checks. It found one duplicated position in the
4142353 check (24 entries, 23 unique). Collapsing identical time and
position pairs left every margin unchanged. All nine follow-up results
agreed. Repeated comparisons are not independent biological observations.

A third source or an incoming echo mislabeled as a wearer's emission
would break the interpretation. Shared earlier rhythms remain possible.
The decisive next data are continuous synchronized recordings with A's
source verified and the same waveform measured on B before the return,
including periods with no subsequent mark.

## Does another position table change the two open cases?

[Planned after the nine-hit check](https://github.com/weals-theater/whales2human/commit/3cd6a3d5095f69c42a246069e521f7cd39fa6439).
[@vezmenov checked agreement between releases](https://github.com/DenisSergeevitch/whales2human/pull/385#issuecomment-7895524065).
We instead replaced the train positions on device b with minute positions
from [Isojunno's S148M](../../SOURCES.md#s148m-norwegian-minute-records)
and repeated the travel calculation. We found 739/743 complete minutes
on 182b and 806/830 on 186b. There were none on 182a or 186a, so we
kept S299R on device a. The lowercase device suffix stays fixed when
caller and recipient swap.

Allow another 60 s of motion on the minute side for uncertainty about
when in a bin the position applies. Each hit has ten minute estimates
within ±300 s. All nine pass the within-tag consistency checks. **The
same seven returns are excluded.** For 3671239 and 3672677 the largest
excesses are −366 and −828 m. Treating the minute location as exact at
bin start instead gives +234 and −228 m. That would exclude an eighth,
but the timing assumption decides the change. Keep both cases open.

Independent code reproduced all 18 excesses within 0.000001 m. Both
releases may share tracks. Agreement tests sensitivity to representation
on one device and gives no independent error bound for either whale.
