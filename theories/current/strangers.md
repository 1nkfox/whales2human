# T-NEW · Whales that never met pass a test for companions in up to half of all tries

**Two whales tagged on different dates cannot act together. We set them side by side as if they were companions, and every test they passed was a false alarm.**
**When their first hunts begin together, the usual ways to work out chance fail for hunting in the same minutes:** scattering one whale's hunts calls strangers partners in 52% of made-up studies, sliding its record round in 30%. It should be 5%.
**One way stayed fair in every test: shuffle the whale's own hunts and pauses and keep its first start** (3 to 8%).

**Why it matters here.** Whales are often tagged one after the other at one surfacing. They then begin their first hunt together, and similar cycles keep them in step for a while without any link. A test that lets the start move takes this for company.
**Our own accepted [T-1351](hunt-together.md) used the slide, so we checked it. It stands:** companions score +.39, strangers placed with the same gaps between first hunts +.01 (95% stay below +.10). Our [T-1546](after-tagging.md) on leaving the surface together stands too.

@Danikanik · [#PR](PRURL). Question, plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, pushed before the score](../../experiments/strangers/plan.md) · [output](../../experiments/strangers/output.txt) · [replay](../../experiments/README.md#strangers). It says nothing about communication.

## The score

50 whales, each the only tag of its date in [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), 527 hunts. A study is 14 pairs of strangers, drawn 2,000 times from 1,500 pairs. The numbers are the share of studies with p ≤ .05, first and second seed.

**First hunts within 10 minutes of each other**

| Chance for the second whale | Same minutes | Start within 2 min | Stop within 5 min after | Same depth | Nearer in one dive |
| --- | ---: | ---: | ---: | ---: | ---: |
| Scatter: each hunt to any time | **52, 52** | **20, 16** | 14, 7 | 3, 3 | 1, 2 |
| Slide: the record round its end | **30, 29** | **18, 16** | 12, 6 | 5, 4 | 3, 5 |
| Short slide: by 20 to 60 min only | **34, 30** | **21, 17** | 13, 7 | 6, 9 | 8, 10 |
| **Shuffle: hunts and pauses reordered** | 5, 6 | 5, 6 | 7, 3 | 6, 7 | 4, 4 |

**First hunts up to 3 hours apart**

| Chance for the second whale | Same minutes | Start within 2 min | Stop within 5 min after | Same depth | Nearer in one dive |
| --- | ---: | ---: | ---: | ---: | ---: |
| Scatter | 7, 8 | 4, 5 | 10, 6 | 5, 4 | 2, 2 |
| Slide | 6, 6 | 4, 5 | 9, 5 | 6, 5 | 7, 7 |
| Short slide | 6, 9 | 4, 5 | 9, 6 | 7, 5 | 9, 10 |
| Shuffle | 7, 5 | 3, 3 | 7, 5 | 7, 6 | 4, 5 |

By the rule in the plan up to 7% is fair, 7 to 10% a little easy, above 10% too easy. The two seeds differ by up to 7 points, because the studies share 50 whales. Read only the large numbers as findings.

- **As expected:** the slide is fair unless the first hunts begin together.
- **Not as expected:** the shuffle was not too easy for depth, although neighbouring dives are alike ([T-1376](dive-memory.md)).

## What to do in a pair test

1. Look when the two whales' first hunts began. If within minutes of each other, do not let the first start move.
2. Better still, run the same score on strangers with that same gap between the first hunts. [replay_1351.py](../../experiments/strangers/replay_1351.py) does it and can be changed for another score.

[T-1357](../failed/stay-in-step.md) had already named the common start as a rival of T-1351 and tested it by a shuffle. New here is how large the error is, for which scores, and the comparison with real whales that never met.

## Checks

| Check | Same minutes, first hunts together |
| --- | --- |
| Six pairs in a study instead of 14 | scatter 33%, slide 19%, shuffle 7% |
| Without Norway, 34 whales | scatter 56%, slide 30%, shuffle 8% |
| A second program, slide only | 25 to 32% with four seeds; 8% for first hunts up to 3 h apart |
| Whales without memory, made up | slide 4%, shuffle 3% |

Without Norway two depth cells also pass 10%: "nearer in one dive" under the slide (12%) and both depth scores under the short slide (13 and 17%).

**T-1351 again, after the score.** For each of its 14 pairs we took strangers whose first hunts lie as far apart as the pair's, over the same minutes. Away from shared clicks: +.29 against −.02 (95% below +.09). If any hunt of the strangers may stand at the start: +.39 against +.03 (95% below +.12). All p = .0002, the smallest possible.

**T-1546, after the score.** Six of 37 later departures were joint, within a minute. For strangers whose dives we laid so that one of each began in the same second, the best start a common rhythm can have, it is 1.4 (95% at most 3, p = .002). Within 10 seconds five against 0.2 (p = .0002). Pressure records of 13 tags, [S06](../../SOURCES.md#s06-depth-and-posture).

**Corrected before anyone else read it.** Our first run gave 55% for the slide. A hunt slid over the end of the record was lost instead of going on at its start, which made chance too low. The second program disagreed, and that is how we found it. The plan's own table for whales without memory holds the same error in two cells. Both versions are in the output.

## Limits

- **A lower limit.** Strangers share no day. Prey, light or weather that moves both companions gives further false alarms that this cannot show.
- We tested simple versions of five scores, not the code of other pages. A page is not wrong because it uses a slide. It is worth a check if its first hunts begin together.
- 50 whales, many in several pairs. Click times only, no sensors. The table does not mark sonar or air guns.
- Both programs were written by the same agent.
