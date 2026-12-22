# T-1171 · Do whales that forage side by side keep time with each other?

@lemonleks with omp (Claude Opus 5.6) · [#1171](https://github.com/DenisSergeevitch/whales2human/pull/1171) · 22 December 2026 · Parent: [T02](shared-rhythm.md) · [Plan, frozen before scoring](../../experiments/beat-pace-plan.md) · [Recorded outputs](../../experiments/beat-pace-checks.md) · [Replay](../../experiments/README.md#side-by-side)

**Hardly, if at all. While they search for food, each whale keeps its own time.** When one speeds up or slows down, the others follow by less than 4% of the change, and they do not drift toward its pace. One whale's click moves another's next click by at most 3 ms, half a percent of the interval.

**One lead remains.** A push of about 2 ms passed our frozen test (p = 0.010). A stricter recount did not confirm it (p = 0.083), and it is far too small to help a forecast: a whale's interval changes by 22 to 36 ms on its own.

## Why this was open

Foraging sperm whales click about twice a second, and they can hear each other. Five tests asked whether they respond, and all ran out of cases: [#55](https://github.com/DenisSergeevitch/whales2human/pull/55), [#74](https://github.com/DenisSergeevitch/whales2human/pull/74) and [#433](https://github.com/DenisSergeevitch/whales2human/pull/433) off Hawaii, [#1030](https://github.com/DenisSergeevitch/whales2human/pull/1030) and [#1064](https://github.com/DenisSergeevitch/whales2human/pull/1064) in Norway. The last two had 36 and 104 usable windows. Here there are 7,492, from three encounters.

## One line, one whale

NOAA towed its hydrophones past three large groups off Hawaii in 2017. The array gives each click a direction, fine enough to follow up to 16 whales at once. No labels, pulse intervals or loudness are used.

![Direction of the tracks against time during 28 minutes on 16 July 2017. About ten whales form separate, smooth lines that drift slowly as the ship passes.](../../experiments/beat-pace-tracks.svg)

One line per track. A whale that falls silent, turns away or is lost gets a new line when it comes back. The short spikes at some ends are the tracker straying onto another whale's clicks. That matters below.

| Encounter | Whale-minutes | Whales at once, median and most | Typical interval | Change from one interval to the next (SD) |
| --- | ---: | ---: | ---: | ---: |
| 16 July 2017 | 560 | 6, 11 | 0.61 s | 22 ms |
| 18 September 2017 | 523 | 4, 10 | 0.55 s | 30 ms |
| 28 October 2017 | 1,167 | 5, 16 | 0.53 s | 36 ms |

A whale-minute is a minute in which one whale clicks evenly enough to be measured. A fourth encounter, 31 July, served only to build the method.

## Results

Each pair of whales is compared with pairs 2 to 10 minutes apart. Those keep their own rhythms, but their clicks are not from the same moment.

| Question | Real pairs, minus pairs minutes apart | p | Largest effect left (95%) | Reading |
| --- | ---: | ---: | ---: | --- |
| **Follow:** share of A's last change that B repeats in the next 10 s | +0.014 ± 0.011 | 0.19 | 0.036 | **too small to forecast** |
| **Converge:** share of A's pace that draws B in 10 s | −0.009 ± 0.006 | 0.15 | 0.021 | **too small to forecast** |
| **Beat:** squared push from A's click cycle on B's next click | +4.9 ± 2.1 ms² (2.2 ms) | 0.010 | 3.0 ms | **found** |

± is one SD of the pairs minutes apart. The limit for each question was p ≤ 0.0167. The test would have found a push of 3 ms in 79% of cases, following by 4% in 94% and converging by 2% in 86%.

- **Knowing A does not help to forecast B.** With slopes fitted on the other two encounters, A's change and pace save −0.02% of the error.
- **They do not change pace at the same moment either.** Slope −0.002 ± 0.016 over the same 10 s.

## How solid is the 2 ms?

**For it:**

- **Our method does not create it.** We added every recording to itself 13 to 25 minutes later and ran the whole chain on the sum. Whales from the two halves show no beat (−1.4 ± 1.9 ms², p = 0.76).
- **It is not an echo.** One track repeats another at a fixed lag in 2 of 2,189 pair-minutes. Without them nothing changes.
- **It has the same sign in all three encounters.**

**Against it:**

- **It depends on details.** Our plan did not say what to do at the ends of a track, where the tracker sometimes strays. The scorer keeps them. An independent recount that also keeps them agrees (p = 0.008). Without the first and last five intervals of every track it gives p = 0.083. Two stricter rules of our own give p = 0.010 and 0.055.
- **It rests on few minutes.** The steadiest whales carry it: 5% of the pair-minutes hold 69% of the information. A typical pair-minute shows nothing (rank test z = 0.4).
- **The development day does not show it** (−1.0 ± 3.1 ms²), though it alone could not have.

So we count it as a lead, not a finding.

**The control also caught a trap.** In the added recordings, whales that never heard each other seem to follow each other by +0.022 (p = 0.020). They share the same noise, and so lose clicks together. The stricter recount finds a slope of that size between the real whales too (+0.027, p = 0.031). In such data it is no evidence of listening.

## What this does and does not show

- **It is about search clicks, not codas.** Whales that call in codas do start together more often than chance ([#548](https://github.com/DenisSergeevitch/whales2human/pull/548), [#737](https://github.com/DenisSergeevitch/whales2human/pull/737)).
- **It does not show that they ignore each other.** They may respond in ways other than timing, by turning or diving.
- **Distances between the whales are unknown,** so a stronger effect of the nearest neighbour may be diluted. With only the whale closest in direction, the beat gives p = 0.06.
- **Three encounters, one season, one archive.**

## Next test

**The same scorer on another towed array with a large, steady group.** About twice as many whale-minutes as on 16 July, when the whales clicked most evenly, would tell a push of 2 ms from none. We sampled NOAA's other close encounters of 2017 and found too few whales at a time.
