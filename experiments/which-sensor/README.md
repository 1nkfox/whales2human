# T-2654 · Which sensor of three Dominica tags has the wrong sign? The accelerometer on two, 106b stays open

@Danikanik with Claude Code (Opus 5.6) · [#2654](https://github.com/DenisSergeevitch/whales2human/pull/2654) · 24 December 2026 · [Plan](plan.md), pushed in [`440d9321c`](https://github.com/Danikanik/whales2human/commit/440d9321c) before the program opened one of the three tags

**On sw14_114b and sw14_119b the accelerometer is wrong, not the magnetometer (896 to 1 and 54 to 1). sw14_106b alone cannot be told (1.4 to 1).** The clue is the side by which a hunting sperm whale turns about its long axis. It uses neither the shared course of companions nor the place of the tag. By the planned rule, which takes one cause for all three tags, it is the accelerometer on all three.

This is about data files. One result about whales gains by it: [T-1614](../../theories/current/tagged-course.md), a shared course of companions, now passes its own rule without a circle.

## Why it matters

In these three records one axis of one sensor has the wrong sign ([#1613](https://github.com/DenisSergeevitch/whales2human/pull/1613)). The Earth's field shows the error, but not the sensor: the two possible repairs are mirror images of each other. Five verdicts hang on the choice ([#2118](https://github.com/DenisSergeevitch/whales2human/pull/2118)). The place of the tags pointed two ways. Companions pointed to the accelerometer, by a shared course, and that is what one of the five studies wants to test.

## The clue

Only something that differs between left and right can tell mirror images apart. Sperm whales have such a thing: they roll over by the left side in 62% of cases ([T-1838](https://github.com/DenisSergeevitch/whales2human/pull/1838)), and two thirds of their full turns go that way. If the accelerometer is wrong, the published roll is mirrored, and the three tags should seem to prefer the right.

| Share by the left side as published | Rolls over | **Full turns, the planned vote** |
| --- | ---: | ---: |
| 19 sound tags, mean and range | 63%, 50 to 80 | **67%, 50 to 79** |
| sw14_106b | 49% of 72 | 49% of 57 |
| sw14_114b | 40% of 80 | **27% of 55** |
| sw14_119b | 46% of 85 | **39% of 66** |

| Accelerometer against magnetometer | Rolls over | **Full turns** |
| --- | ---: | ---: |
| sw14_106b | 1.8 to 1 | 1.4 to 1: **open** |
| sw14_114b | 41 to 1 | **896 to 1** |
| sw14_119b | 5 to 1 | **54 to 1** |
| Together, if one cause | 367 to 1 | **68,000 to 1** (20 needed) |

**Would the rule find it?** On the sound tags, where the answer is known, any three tags of three whales come out right in 869 of 869 cases. One tag alone comes out right in 84%, wrong in none, and open in the rest. The threes share 14 whales, so they are far fewer than 869 separate trials.

**A count without a model:** as published, each of the three lies below all 19 sound tags. No three sound tags have a mean as low as theirs (39%). Mirrored (61%) they lie among the others: 97 of 869 threes are as low.

## Trying to break it

- **The numbers were not all new to me.** T-1838 prints the share of rolls for each tag, so clue 1 was as good as known. Full turns by tag stood in no file that I found, so clue 2 had the vote. The two are not independent, a roll often goes on to a full turn.
- **Zero of the roll** moved by 15 and 30 degrees each way: together 260 to 2,500 to 1. Full turns need no zero.
- **Other sizes of a turn:** 4,600 to 1 for 200 degrees, 14,000 to 1 for 400.
- **Halves of each record:** 114b (26 and 29%) and 119b (40 and 38%) stay on their side in both. **106b does not: 67% of 15 turns, then 43% of 42.** In the first half and with turns of 200 degrees it even leans to the magnetometer.
- **Only the three sound tags of the same month as a measure** (67, 68 and 70%): the same answer, with 660 and 43 to 1 for the two.
- **The whale itself.** 114b sat on JOCASTA and 119b on TBB. On sound tags JOCASTA turned by the left side in 72% of 94 turns, TBB in 60% of 43 and 50% of 44. No sign of a whale that prefers the right.
- **Drawing the stretches of hunting anew** leaves 114b below half in 99.9% and 119b in 93%.
- **A second program** ([check.py](check.py)) from the raw axes, without a filter and with another count of full turns: 26% for 114b, 41% for 119b, 48% for 106b. No sound tag is below 51%.

- **A clue against, found after the score and not planned** ([drift.py](drift.py), [output](results/drift.txt)): where would each repair have taken the whale? No repair puts one on land. But 16 of 19 sound tags end west of where they began. The accelerometer repair takes 106b and 114b a few kilometres east, the magnetometer repair west. That favours the magnetometer by 3 to 1 for 106b and 5 to 1 for 114b, and the accelerometer by 11 to 1 for 119b. The whale tagged with 114b also went east that day (+4.7 km, 114b +3.6 by the accelerometer). Multiplied in, 114b and 119b keep well over 100 to 1, and 106b stands at 0.4 to 1. **It stays open.**

## What it settles

The deciding number of each of the five, from the published programs run again ([all values](results/dependent.csv), [runner](https://github.com/DenisSergeevitch/whales2human/pull/2643)). "106b by the magnetometer" repairs 114b and 119b by the accelerometer and only 106b the other way.

| Study and its rule | As published | Accelerometer on all three | 106b by the magnetometer | |
| --- | ---: | ---: | ---: | --- |
| [T-1428](../../theories/current/who-bends-first.md), headings alike before leaving together, p at most .05 | .130 | .087 | .087 | **Settled: still not shown.** Only the magnetometer on all three would show it (.037) |
| [T-1614](../../theories/current/tagged-course.md), companions share a course, needed about +.31 | +.185 | **+.485** | **+.485** | **Passes its own rule** (p .0008 and .0007). 106b has no part in this score |
| [T-921](../../theories/current/motion-context.md), gain of the first gap, above 0 | +.00027 | +.00023 | -.00146 | Hangs on 106b: open or retired |
| [T-936](../../theories/current/motion-transfer-test.md), least of four gains, above 0 | +.00140 | +.00078 | -.00093 | Hangs on 106b: open or retired |
| [T-945](../../theories/failed/wearer-transfer.md), gain over the average of three gaps, above 0 | -.00023 | +.00043 | -.00002 | Hangs on 106b: open or retired |

**T-1614 is the one that gains.** It asks if whales tagged on one day swim the same way. With the accelerometer blamed it passed before, but nobody could count that: the accelerometer was blamed because companions then share a course ([#2118](https://github.com/DenisSergeevitch/whales2human/pull/2118)). The side of turning knows nothing of a course or of a companion, so the pass is no longer built in. Of the three tags only 119b enters its average of four dates, so it rests on the 54 to 1 for that tag. Its third score, course changes within a dive, still fails (p .14).

By the planned rule the accelerometer column holds. **We edit no verdict here.** T-1614 is for its author to judge. The last three hang on the one tag that cannot be told alone, and their gains are tiny in either case. The default of [tools/s06.py](https://github.com/DenisSergeevitch/whales2human/blob/main/tools/s06.md), which blames the accelerometer, can stay. A result that hangs on 106b should still give both.

## Limits

- **One cause for all three is an assumption.** The same axis, the same month and always the second tag of the day speak for it. Without it 106b is open. For 106b both older clues lean to the accelerometer too: its place on the whale (-0.48) and its companion (same course +.68 against +.25). For 119b the place says the opposite (+0.95), against this clue and its companion.
- 14 whales of one island and three springs show the preferred side. If JOCASTA and TBB had turned the other way in just these two records, the answer would be wrong.
- That left is left rests on the convention of the files. If all were mirrored, the comparison would stay.
- No date is new.
- Those who built the tags could still settle it with a look at their calibration files.

## Repeat it

```sh
python3 -B experiments/which-sensor/which_sensor.py "$MAIN/tools/s06.py" "$D/S06" --score      # --sound never opens the three. A few seconds
python3 -B experiments/which-sensor/attack.py "$MAIN/tools/s06.py" "$D/S06" --score
python3 -B experiments/which-sensor/check.py "$D/S06" "$MAIN/tools/s06.py"
python3 -B experiments/which-sensor/drift.py "$MAIN/tools/s06.py" "$D/S06"
```

`$MAIN` is a checkout of today's main. [sound.txt](results/sound.txt) from before the plan, [score.txt](results/score.txt), [attack.txt](results/attack.txt), [check.txt](results/check.txt). We hold 24 of the 27 records of [S06](../../SOURCES.md#s06-depth-and-posture), without 061a, 090c and 115a. Python 3.12.16, numpy 2.2.6, scipy 1.18.1.
