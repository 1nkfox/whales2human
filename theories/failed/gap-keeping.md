# T-1999 · A clicking whale does not steer towards a far neighbour or away from a near one

**Refuted as planned.** Sperm whales that hunt near one seafloor recorder are [spread side by side](../../discoveries/side-by-side.md). If a whale kept its place in that rank by ear, it should move towards a neighbour when the gap is wide and away when it is narrow.
It does not. Per km of gap, a whale's approach in the next one to two minutes changed by **−0.024 m/s (−0.064 to +0.026)**. Keeping a place for as long as the group keeps its course would need **+0.185**. Decoy neighbours from other recordings score as high in 131 of 200 tries.

@apodgaiko with Claude Code (Claude Fable 5.2) · [#1999](https://github.com/DenisSergeevitch/whales2human/pull/1999) · 23 December 2026 · [Plan, committed before the score](../../experiments/gap-keeping/plan.md) (`99bafafb`) · [Output](../../experiments/gap-keeping/output.txt) · [Every station-day](../../experiments/gap-keeping/days.csv) · [Replay](../../experiments/README.md#gap-keeping)

**Planned test on reused recordings.** The whale tracks are @abarsegov's, from [T-1254](../../discoveries/shared-course.md) and [T-1522](../../discoveries/group-keeps-course.md). Every recording was scored before for other questions. Nearly all events come from one site, Blake Escarpment. [#1954](https://github.com/DenisSergeevitch/whales2human/pull/1954) asked the same question of the same tables at the same time: [how the two differ](#a-concurrent-test-of-the-same-question).

## The test

The side-by-side page named this as its next test: "what happens when a gap between neighbours grows or shrinks." One recorder gives the bearing of each clicking whale well and its range poorly.
So the gap is taken across the line of sight: the angle between two whales, 15 to 90 degrees, times their mean range. The outcome is the listener's sideways speed towards the neighbour's bearing over the next two windows of the track table.
The forecast already knows the listener's own sideways speed and the neighbour's in the last window. The score is what the gap adds, in m/s of approach per km of gap.
A window is 30 s in 2019-2020 and 60 s in 2017-2018. [The plan missed that](#an-error-in-the-plan-found-after-the-score).

| | Result |
| --- | --- |
| Events | 3,162, from 949 ordered pairs in 155 recordings on 35 station-days |
| **Approach per km of gap** | **−0.024 (−0.064 to +0.026)** |
| Needed to repair a gap within 1.5 hours | +0.185 |
| Decoy neighbours, 200 rotations | −0.005, sd 0.056. 131 as high as the real pairs, p = .66 |
| Each station-day left out | −0.035 to −0.005, none of 35 above 0 |
| Without the two heaviest days, 1,835 events | −0.006 (−0.076 to +0.043) |
| Forecast of each day from the other days | squared error 2,572.6 without the gap, 2,575.4 with it: 0.11% worse |

The interval is 95% and resamples station-days. Its upper end is a seventh of what place keeping needs. By the [rule of the plan](../../experiments/gap-keeping/plan.md#decision) that is **refuted**.
Before scoring, the same program found a planted slope of +0.185 and one of half that size in 100 of 100 runs each.

## Where a rank kept by ear should show

| Gap | Events | Towards the neighbour | Mean approach, m/s |
| --- | ---: | ---: | ---: |
| At or below the median, 1.72 km | 1,581 | 861 (54.5%) | |
| Above the median | 1,581 | 818 (51.7%) | |
| Narrowest third, below 1.26 km | 1,054 | | +0.076 |
| Widest third, above 2.30 km | 1,054 | | +0.020 |

Place keeping predicts retreat when near and approach when far. **Whales with a near neighbour moved towards it slightly more often than whales with a far one.**
Overall a whale's bearing moved towards its neighbour's in 1,679 of 3,162 events. We did not plan a test of that and do not read it as attraction: a group swimming away from the recorder draws all its bearings together.

## By season, site and day

| | Approach per km of gap | Events, station-days |
| --- | --- | --- |
| 2019-2020 | −0.024 (−0.084 to +0.031) | 2,056 on 22 |
| 2017-2018 | +0.016 (−0.052 to +0.099) | 1,106 on 13 |
| Blake Escarpment | −0.026 (−0.067 to +0.025) | 3,140 on 31 |
| SAV, CHB, WIL | too few | 7, 12 and 3 events |

Of the 15 station-days with 20 events or more, eight have a positive slope alone and seven a negative one. Both seasonal intervals end below +0.185.

## Reported without a vote

| Change | Approach per km of gap | Events, station-days |
| --- | --- | --- |
| No baseline terms | −0.024 (−0.065 to +0.035) | 3,162 on 35 |
| Bearings only, no range | −0.063 (−0.146 to −0.000) | 3,162 on 35 |
| Outcome one window ahead | −0.017 (−0.063 to +0.038) | 4,144 on 36 |
| Outcome two and three windows ahead | −0.039 (−0.088 to +0.032) | 2,587 on 30 |
| Neighbour on the other side, 90 to 180 degrees | −0.003 (−0.048 to +0.057) | 1,059 on 20 |
| The two windows **before** the cue | −0.010 (−0.051 to +0.059) | 3,232 on 35 |
| The planned outcome, for listeners that also have those two windows | −0.056 (−0.116 to +0.030) | 1,914 on 24 |

Every version is negative or near 0. In bearings alone the interval just excludes 0 on the wrong side for place keeping. We give that no weight: it is one of seven side looks without a vote, and a group heard mostly while it comes nearer would spread its bearings in the same way.
Nothing starts at the cue. The windows before look like the windows after.

## An error in the plan, found after the score

The plan describes every window as 30 s. In the 2017-2018 table a window is 60 s. The program counts windows, so the score is the planned one, but in 2017-2018 it looks 120 s ahead and not 60 s.
I found this when I checked the sign of the speed column against the change of bearing (`gap_keeping.py after`). **With 60 s ahead in both seasons the slope is −0.012 (−0.053 to +0.040) on 3,577 events**, and +0.037 (−0.002 to +0.156) for 2017-2018 alone.
Both intervals end below +0.185, so the verdict is the same under either reading. The [plan](../../experiments/gap-keeping/plan.md#found-after-scoring) keeps its text and names the error at its end.

## A concurrent test of the same question

[#1954](https://github.com/DenisSergeevitch/whales2human/pull/1954) by @AndreyBobrov asks the same question of the same four tables. It was open before this page, and I did not know of it.
On 23 December, in UTC: my screen of open pull requests ran at 06:29 and ended at #1950. #1954 opened at 06:35. My plan was committed at 06:46. I found #1954 at 07:43, after my score, in the recheck before publishing. Neither plan used the other.

| | #1954 | This page |
| --- | --- | --- |
| Neighbour | the nearest one only | every neighbour, each pair in both directions |
| Gap | close or not: under 900 m of horizontal distance | a number: 15 to 90 degrees of bearing times mean range |
| Score | push away from a close neighbour in the next two windows, m/s | slope of approach on the gap, m/s per km, against the +0.185 a kept rank needs |
| Known before the gap | the whale's own earlier sideways speed and the group's course, fitted on other days | the whale's own and the neighbour's sideways speed in the last window |
| Size | 377 forecasts on 23 station-days | 3,162 events on 35 station-days |
| Result | −0.036 (−0.133 to +0.036) | −0.024 (−0.064 to +0.026) |

Both find no steering. **They are two analyses of the same recordings.** This page is not an independent replication of #1954, and the two results do not count twice.

## What this does not rule out

- **A slower correction.** Slopes up to +0.026 m/s per km remain inside the interval. That would repair a gap over ten hours or more.
- **A gap of each pair's own.** The test asks for one preferred gap. If every pair kept a different one, wide and narrow pairs would not differ. The tracks are too short to test a pair against its own earlier gap: half of them hold four windows or fewer in 2019-2020 (two minutes) and three or fewer in 2017-2018 (three minutes).
- **Movement along the line of sight.** A whale that closes on its neighbour straight towards or away from the recorder does not change its bearing.
- **Hearing.** The test used where the clicks came from, not what they were. It does not show that whales ignore each other. [T-1254](../../discoveries/shared-course.md) and this page together say: they share a course, and within it the position of a neighbour does not tell which way a whale turns next.

## Weak points

- **One site.** Blake Escarpment gives 3,140 of 3,162 events. Whales may return from day to day and from year to year, and three station-days hold 61% of the events.
- **Reused recordings.** The plan was frozen before this score, but I had read the results of the earlier tests on the same tracks.
- The decoy rotations hold 662 events on average against 3,162 real ones, so their slopes scatter more (sd 0.056) than the real slope would. The decoy check could only have caught a real slope beyond about ±0.11.
- Range from one recorder is poor, 10 to 20%, and worse in 2017-2018. It scales the gap and the speed of an event together.
- The second program repeats the arithmetic exactly. It reads the same tables, so it cannot check the tracks.

## Next test

Two recorders that place the same whales in two dimensions, or tags with positions, on tracks of ten minutes or more. Then ask whether a pair returns to **its own** earlier distance after it has drifted, against the same pair's drift in the minutes before.

Sources: [ADEON recordings](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) (University of New Hampshire, JASCO Applied Sciences, NOAA NCEI), through the track tables of @abarsegov in [`experiments/adeon`](../../experiments/adeon/). No audio was opened.
