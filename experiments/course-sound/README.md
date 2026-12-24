# T-2659 · Tagged whales off Dominica that hunt at the same time share a course: the test of T-1614 passes without a doubtful compass

@Danikanik with Claude Code (Opus 5.6) · [#2659](https://github.com/DenisSergeevitch/whales2human/pull/2659) · 24 December 2026 · [Plan](plan.md), pushed in [`ad313a9fb`](https://github.com/Danikanik/whales2human/commit/ad313a9fb) before our program computed a pair of companions. Question, test and rule by @abarsegov ([T-1614](../../theories/current/tagged-course.md))

**Two whales that hunt at the same time point the same way: +.48 on a scale from -1 to +1. Whales of other dates give +.09, and +.33 was needed (p .0013).** All eight whales carried sound compasses. So the shared course that the bottom recorders heard [at one site in the Atlantic](../../discoveries/shared-course.md) is also there in another sea, with another method, on whales with names.

**It is a second reading of spent dates, not new evidence from new whales.** T-1614 prints the score of every pair, so the +.48 could be worked out beforehand. What the plan decided, and what was not known, is the chance level, the p and the rest of this page.

## Why it can be decided now

T-1614 stood at "we cannot say yet" for two reasons. Both are gone:

- **One of its four dates hung on sw14_119b,** whose compass can be repaired in two ways. With one the test passed, with the other not. Here that tag is not opened.
- **Three of its seven dates were left out,** because nothing could check their clocks. Photographs have since done so, to within 2 to 5 seconds ([T-2023](https://github.com/DenisSergeevitch/whales2human/pull/2023)). The plan of T-1614 asks for 20. That lets in 10 April 2015, a date with two sound compasses.

| Date | Whales | Minutes | Score |
| --- | --- | ---: | ---: |
| 19 March 2015 | Fork, Nalgene | 96 | -.13 |
| | Fork, Tweak | 295 | +.37 |
| | Nalgene, Tweak | 90 | +.40 |
| 31 March 2015 | Pinchy, Fork | 269 | +.61 |
| 1 April 2015 | TBB, Sam | 247 | +.50 |
| **10 April 2015, new** | Laius, Soph | 64 | +.60 |
| **Average of the dates** | | | **+.479** (+.31 to +.61) |
| Strangers, 95% below | | | +.332 |

Published program, unchanged. Records end where the tag came off ([T-2428](https://github.com/DenisSergeevitch/whales2human/pull/2428)).

**The second score passes too.** Given the whale's own last five minutes, the companion's course says something about the next two: partial correlation +.14 (strangers +.03, p .003). Given also the whale's own older course +.10 (p .001). **That does not mean that a whale follows.** Its own five minutes are a rough measure of its course, and a companion on the same course makes it better.

**They do not turn together** within a dive: +.01 (p .45), as T-1614 found.

## Trying to break it

All but one of these were in the plan.

| | Score | Needed | p |
| --- | ---: | ---: | ---: |
| **Four dates, sound compasses (the vote)** | **+.479** | +.332 | .0013 |
| Files as released, loose tags not cut | +.478 | +.332 | .0016 |
| Without 19 March / 31 March / 1 April / 10 April | +.57 / +.44 / +.47 / +.44 | +.40 / +.36 / +.36 / +.36 | .003 / .014 / .006 / .014 |
| Against strangers at the same time of day | +.479 | +.364 | .003 |
| The common direction of all whales taken away first | +.420 | +.194 | .0004 |
| [Second program](check.py), course from the raw axes | +.478 | +.342 | .003 |
| **Without the published posture,** course of the nose from raw gravity, field and pressure (added, [plan](plan.md#added-on-24-december-after-the-score)) | +.478 | +.338 | .0017 |
| **Seven dates,** the accelerometer wrong on all three broken tags | +.540 | +.270 | < .001 |
| 106b by the magnetometer | +.478 | +.272 | < .001 |
| 119b by the magnetometer | +.405 | +.237 | .0005 |
| Both by the magnetometer | +.343 | +.240 | .003 |
| The magnetometer wrong on all three | +.257 | +.251 | .045 |

- **The drift of the published angles does not make it.** [#2647](https://github.com/DenisSergeevitch/whales2human/pull/2647) by @sergey-nechaev, still open, finds that pitch, roll and heading drift during dives in ten files, three of them in this vote (090a, 091a, 100a). Both our programs read these angles. [nose.py](nose.py) does not: in each dive it finds the direction on the tag along which gravity explains the vertical speed best, as that work proposes, and follows it with the raw compass. It explains 61 to 99% of the vertical speed in every dive, and the published heading is off by 8 degrees or less on average over a dive ([noses](results/nose-fit.txt), [score](results/nose.txt)). The rule was pushed in [`b2cdf3b4b`](https://github.com/Danikanik/whales2human/commit/b2cdf3b4b) before this run. The second score passes too (+.15, p .003), the third does not.
- **With seven dates the answer no longer hangs on a tag.** It passes with every repair we tried, the last one only just. Which sensor is wrong is the question of [#2654](https://github.com/DenisSergeevitch/whales2human/pull/2654).
- **All whales here lean to the west-northwest** (295 degrees from magnetic north, a mean length of .28). So strangers agree a little too. Taking that direction away lowers the companions to +.42 and the strangers to below zero.
- The second score passes in the four dates and with four of the five repairs of the seven dates. With the magnetometer wrong on all three it does not (+.07, p .08).

## Limits

- Eight whales, TBB and Fork on two dates each, one island, one spring. Four dates carry the test.
- One pair of six does not share a course (Fork and Nalgene, -.13).
- Whales tagged on one day were near each other. That companions share a course says nothing about whales far apart, and nothing about listening.
- Heading is where the body points. The whale may drift.
- T-1614's author warned that a view of the sound pairs chosen after the score is no honest test. The dates here follow from its rule for clocks and from leaving out broken compasses, but I knew the numbers when I set this up. New dates would be better.

## Repeat it

```sh
python3 -B experiments/course-sound/course_sound.py "$MAIN/tools/s06.py" "$D" sound      # 2 minutes. Then blind, seven (10), breaks (7), rivals (1)
python3 -B experiments/course-sound/check.py "$D/S06"
python3 -B experiments/course-sound/nose.py "$MAIN/tools/s06.py" "$D" vote      # 2 minutes. fit: the noses alone, no companions
```

`$MAIN` is a checkout of today's main, `$D` as [for T-1614](../README.md#do-tagged-whales-share-a-course): the prh files of [S06](../../SOURCES.md#s06-depth-and-posture) and the [S19A](../../SOURCES.md#s19a-retagged-deployment) table as `s19a.csv`. Output: [vote](results/sound.txt), [blind run](results/blind.txt), [seven dates](results/seven.txt), [breaks](results/breaks.txt), [rivals](results/rivals.txt), [second program](results/check.txt). Python 3.12.16, numpy 2.2.6, scipy 1.18.1.
