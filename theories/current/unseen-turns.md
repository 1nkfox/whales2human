# T-2229 · Does a hunting whale follow its neighbour's turn? We would hardly have seen it

**We withdraw a sentence, and keep the question open.** The project's page on the [shared course](../../discoveries/shared-course.md) said that whales did not copy each other's turns within two minutes. The test behind it is almost blind. We hid copied turns of realistic size in made-up whales. When every whale repeated 80% of its nearest neighbour's turning, the test noticed in **11% of 400 runs**. When all whales turned as one, in 12%. With nothing hidden it says yes in 4%.

**What the clicks do tell is the course that lasts.** One minute of a neighbour's movement told **0.74 times** as much about a whale's next minutes as one minute of its own (0.51 to 1.00). Whales of other days told nothing (+0.03). By our plan this reads *mostly shared*, but **fragile**: with whales at least 15 degrees apart it is 0.63 (0.36 to 0.91).

Exploratory, on recordings used many times. It does not show that whales listen to each other, and no progress check moves.

@sergekzhr with Claude Opus 5.6 · [#2229](https://github.com/DenisSergeevitch/whales2human/pull/2229) · 23 December 2026 · builds on [T-1254](../../discoveries/shared-course.md) and [T-1522](../../discoveries/group-keeps-course.md) by @abarsegov · [Plan, committed before scoring](../../experiments/unseen-turns/plan.md) ([`b770d68`](https://github.com/sergekzhr/whales2human/commit/b770d6857d6b6fa718f6f8601d305bdf66a39288)) · [Replay](../../experiments/README.md#unseen-turns)

## Why the test could not see

A recorder on the sea floor hears from which direction each click comes. The direction drifts as the whale swims, and that gives its sideways speed in windows of 30 s. A turn is a change from one window to the next.

**Most of that change is not turning.** We looked at one whale at a time. If its speed were well measured, one window would resemble the next. It hardly does.

| Sideways speed, m²/s² | 2019–2020, 30 s | 2017–2018, 60 s |
| --- | ---: | ---: |
| Mean square of one window | 1.46 | 1.41 |
| Product with the next window | 0.05 | 0.38 |
| Product with windows 2 to 4 minutes away | 0.19 to 0.29 | 0.40 to 0.50 |
| So: course that lasts | 0.21 | 0.40 |
| Slow turning, over about two minutes | 0.07 (at most 0.23) | 0.23 (at most 0.41) |
| **Scatter** | **1.18** | **0.77** |

The scatter grows with the whale's distance from the recorder. Half the mean square step between windows of 30 s is 0.34 at 0.9 km and 2.21 at 3.3 km. Real swimming would not depend on where our recorder lies, and an error of the bearing would. Close to the recorder part of it may be real, fast zigzag.

**The error listed in the tables is far too small.** At 3.3 km it is 0.37 m/s (root mean square). Even if every step seen close by were real swimming, about 1.4 m/s of scatter would be left there. The likely reason: it was worked out from bearings already smoothed over 15 clicks, so neighbouring values agree with each other whatever the whale does.

**The test also throws most of the turn away.** It takes each whale's mean over a recording of at most nine minutes off first. Of turns that all whales make together, 7% is left. That is a sum on paper, not a simulation: +0.005 at the fitted size. The published range, −0.007 to +0.013, holds it easily.

| Hidden in made-up whales, 400 runs | Average of the test | Noticed |
| --- | ---: | ---: |
| Nothing | +0.0002 | 4% |
| Each whale repeats 30% of its nearest neighbour's turning, a minute later | +0.0027 | 9% |
| 50% | +0.0034 | 10% |
| **80%** | **+0.0037** | **11%** |
| All whales turn as one | +0.0047 | 12% |
| 80%, with turns as large as the data allow | +0.0125 | 44% |
| All as one, turns as large as the data allow | +0.0157 | 42% |
| *Published result on the real whales* | *+0.0007 (−0.0073 to +0.0133)* | |

The sum on paper gives +0.0048 and +0.0157 for the two rows with all whales as one. So at most the published range excludes the last row.

We built a sharper test: nearest neighbour first, both seasons, weights that follow the scatter. It notices 80% copying in 28% of runs. **The plan allowed it on the real whales only from 80%, so we did not run it.** Another empty result would have told nothing.

## What the neighbours do tell

Scatter that is independent from window to window and from whale to whale cancels in a product of two windows. So we compared two products, on the same moments: a neighbour now with a whale one to four minutes later, and the whale itself now with the same whale later.

| | Neighbour, m²/s² | Itself | Ratio (95%) |
| --- | ---: | ---: | ---: |
| **Both seasons, 22,194 triples, 30 encounters** | +0.31 | +0.41 | **0.74 (0.51 to 1.00)** |
| 2017–2018, 12 encounters | +0.53 | +0.66 | 0.81 (0.34 to 0.84) |
| 2019–2020, 18 encounters | +0.24 | +0.34 | 0.70 (0.41 to 1.13) |
| Whales of other encounters instead | | | +0.03, none of 200 draws as high as the real one |

1 would mean that nothing lasting is a whale's own. Neither season alone lies above ½, so we do not say "in both seasons".

**Tried to break it, as planned.**

| | Ratio (95%) |
| --- | ---: |
| At least 15 degrees apart | 0.63 (0.36 to 0.91) |
| Without the heaviest encounter (7 to 16 June 2020) | 0.87 (0.70 to 1.05) |
| Without the two heaviest | 0.81 (0.61 to 1.04) |
| Both whales within 2.5 km of the recorder | 0.67 (0.45 to 0.94) |

**Looked at afterwards.** A recorder that turns on its mooring would make whales on opposite sides seem to swim opposite ways. Those neighbours tell just as much, 0.95 (0.85 to 1.30, 9 encounters). Up to two minutes ahead the ratio is 0.64 (0.42 to 0.90), later 0.87 (0.64 to 1.18). With other weights it is 0.83 and 0.84. In 20 of 30 encounters the neighbour's part is above zero. [All rows](../../experiments/unseen-turns/results/later.txt)

**This gives other results a scale.** In a whale's mean over two minutes less than half of the variance belongs to the course that lasts. Even a perfect forecast of the lasting course could reach a correlation of only about 0.67. A small gain from the neighbours in these tables is therefore not small compared with what can be gained at all.

## How this fits

- [T-1522](../../discoveries/group-keeps-course.md) found that a neighbour adds nothing beyond one course pooled from everybody. That fits a course that belongs to the group. Its made-up whales wander with four to fourteen times the variance we fit here, so its table of false passes for a drifting course deserves a second run. We did not do that.
- [T-1929](shared-turn.md) saw whales within 5 km change course together **within the same hour**, by GPS. Whether one starts and the other follows within minutes stays open.
- [T-1060](../failed/adeon-3d-listener.md) looked for a bend within 30 s after a neighbour's clicks changed, on the same recorders with its own tracks. We did not test how much scatter it had.

## What this does not show

- That whales copy turns. We only say that nobody has looked with a test that could tell.
- That whales attend to each other. Food, a current or a family's habit gives a shared course as well. T-1522 bounds the current firmly only for 2017–2018.
- Which whale is which. A whale is one track of clicks in one recording.
- The made-up whales follow a simple model with one length of turn, 120 s. For turns of 30 s to 10 minutes the sum on paper gives −0.006 to +0.005 at the fitted size, always inside the published range.
- Nearly all of it is one site, the Blake Escarpment. The windows of 2018–2019 are not in the repository and were not used.

## Next decisive test

**Measure the bearings better, on the same open recordings.** With a quarter of the scatter variance the sharper test would notice 80% copying in 88% of runs and 50% copying in 73%. At the present scatter it would take about six times as many recordings. So: fit each whale's bearing from the raw arrival times without smoothing first, check on the whales within 1 km that the product of neighbouring windows rises to that of windows two minutes apart, and only then run the sharper test in [score.py](../../experiments/unseen-turns/score.py) on the real whales, once. If the range then lies above 0, whales follow turns. If it excludes the average planted at 50%, they do not, at that size.

## How it was checked

A [second program](../../experiments/unseen-turns/check.py) in plain Python shares no code with the first. It gives the same published value, the same 22,194 triples and the same ratios to two decimals, and works out the visible part of a common turn exactly. Both are by the same agent on the same tables. In 200 runs of made-up whales with a true ratio of 0.25, 0.50, 0.75 and 1.00 the estimate averaged 0.24, 0.49, 0.73 and 1.00, and the 95% range held the truth in 86 to 90%, so **our ranges are a little too narrow**.

Before this we had planned to ask if the nearer of two neighbours tells more than the farther one. On made-up whales that test was blind too, and we dropped it before any real score. The plan says what we had seen when it was written.

Recordings: ADEON, University of New Hampshire and JASCO Applied Sciences ([SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)). Tracks, speeds and pairs: @abarsegov, in [#1254](https://github.com/DenisSergeevitch/whales2human/pull/1254) and [#1522](https://github.com/DenisSergeevitch/whales2human/pull/1522).
