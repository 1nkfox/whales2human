# T-2654 · Which sensor of three Dominica tags has the wrong sign? The accelerometer on 114b, 119b only leans that way, 106b stays open

@Danikanik with Claude Code (Opus 5.6) · [#2654](https://github.com/DenisSergeevitch/whales2human/pull/2654) · 24 December 2026 · [Plan](plan.md), pushed in [`440d9321c`](https://github.com/Danikanik/whales2human/commit/440d9321c) before the program opened one of the three tags

**The accelerometer is wrong, not the magnetometer: on sw14_114b nearly without doubt. On sw14_119b the evidence leans that way without settling it, on sw14_106b it cannot be told.** The planned clue, the side by which a hunting sperm whale turns about its long axis, says 896 to 1, 54 to 1 and 1.4 to 1. By the planned rule, which takes one cause for all three tags, it is the accelerometer on all three.

**On 119b there is evidence against.** The tag would have sat back to front, which none of 23 sound tags did. With that counted about 2 to 1 remain, or 25 to 1 with the drift of the tracks, which is itself a clue about course ([all clues together](#all-clues-together)).

This is about data files, not about whales.

**Corrected on 24 December, after the [review](https://github.com/DenisSergeevitch/whales2human/pull/2654) by @DenisSergeevitch.** The first version said that T-1614, a shared course of companions, now passes "without a circle". It does not. The 25 to 1 for 119b holds the drift, a clue about course, and course is what T-1614 tests. The first version also called T-1428 settled. It hangs on 119b.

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
- **Without the published posture** ([nose.py](nose.py), [output](results/nose.txt), written after the review). [#2647](https://github.com/DenisSergeevitch/whales2human/pull/2647) by @sergey-nechaev, still open, finds that pitch and roll drift in ten of the files, 106b and 114b among them. So I counted the turns about the whale's nose, found in each dive from raw gravity and pressure alone, as that work proposes. Sound tags 67% (51 to 84), the three 47, 27 and 36%: 3, 818 and 123 to 1. The same picture.


## All clues together

After the score I put every clue that does not use a companion on the same scale. This table was not planned. Above 1 speaks for the accelerometer.

| | 106b | 114b | 119b |
| --- | ---: | ---: | ---: |
| Full turns by the left side (planned) | 1.4 | 896 | 54 |
| Place: the tag points to the whale's head, as on 23 of 23 sound tags ([#1613](https://github.com/DenisSergeevitch/whales2human/pull/1613)) | 24 | 24 | **1/24** |
| Drift: 16 of 19 sound tags end west of where they began ([drift.py](drift.py), [output](results/drift.txt)) | 0.3 | 0.2 | 11 |
| **All three multiplied** | **about 10** | **about 4,500** | **about 25** |
| **Without the drift, for questions about course** | **about 34** | **about 21,500** | **about 2** |

- **114b** is settled by any reading.
- **119b** is not settled. The planned clue and the place of the tag nearly cancel. Only the drift takes it past our 20 to 1, and with the other ways of counting turns the three together run from 5 to 30. That 114b, tagged five days earlier with the same axis wrong, has a wrong accelerometer makes the same fault likely here, but does not prove it.
- **106b** leans to the accelerometer and stays open.
- 24 to 1 is what 23 of 23 can carry at most. The drift is dead reckoning at a steady speed, and whales of one day go the same way, so it is a weak clue. It also assumes a common course, so it must not be used for a study that asks about one. No repair would have put a whale on land.
- The companions ([#2118](https://github.com/DenisSergeevitch/whales2human/pull/2118)) favour the accelerometer on all three. They are left out, because T-1614 tests just that.

## What it settles

The deciding number of each of the five, from the published programs run again by [dependent.py](dependent.py) for all eight choices ([all values](results/dependent.csv)). 114b is repaired by the accelerometer in every column here.

| Study and its rule | As published | Accelerometer on all | Magnetometer on 119b | Magnetometer on 106b | |
| --- | ---: | ---: | ---: | ---: | --- |
| [T-1428](../../theories/current/who-bends-first.md), headings alike before leaving together, p at most .05 | .130 | .087 | **.037** | .087 | **Hangs on 119b**, the only one of the three it opens |
| [T-1614](../../theories/current/tagged-course.md), companions share a course, needed about +.31 | +.185 | **+.485** | +.250, needed +.286 | **+.485** | **Hangs on 119b** |
| [T-921](../../theories/current/motion-context.md), gain of the first gap, above 0 | +.00027 | +.00023 | +.00023 | -.00146 | Hangs on 106b |
| [T-936](../../theories/current/motion-transfer-test.md), least of four gains, above 0 | +.00140 | +.00078 | +.00078 | -.00093 | Hangs on 106b |
| [T-945](../../theories/failed/wearer-transfer.md), gain over the average of three gaps, above 0 | -.00023 | +.00043 | +.00043 | -.00002 | Hangs on 106b |

**None of the five is settled by this page.** Two questions about course hang on 119b, and for those only about 2 to 1 is left. The other three hang on 106b, and their gains are tiny in either case. T-921 and T-945 would also turn if 114b were repaired by the magnetometer, which the planned clue all but rules out.

**T-1614** can be asked without the three tags. [#2659](https://github.com/DenisSergeevitch/whales2human/pull/2659) does so with a fourth date of sound compasses, and there it passes. That pull request is ours, open and not reviewed yet.

By the planned rule, which takes one cause for all three, the accelerometer column holds. **We edit no verdict here.** The default of [tools/s06.py](https://github.com/DenisSergeevitch/whales2human/blob/main/tools/s06.md), which blames the accelerometer, can stay. A result that hangs on 106b or 119b should still give both.

## Limits

- **One cause for all three is an assumption.** The same axis, the same month and always the second tag of the day speak for it. The place of 119b speaks against it.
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
python3 -B experiments/which-sensor/nose.py "$MAIN/tools/s06.py" "$D/S06"
python3 -B experiments/which-sensor/dependent.py "$MAIN/tools/s06.py" "$D" 7 > every.csv   # ten minutes. $D also holds S01/sperm-whale-dialogues.csv and S19A/retag.csv
```

`$MAIN` is a checkout of today's main. [sound.txt](results/sound.txt) from before the plan, [score.txt](results/score.txt), [attack.txt](results/attack.txt), [check.txt](results/check.txt). We hold 24 of the 27 records of [S06](../../SOURCES.md#s06-depth-and-posture), without 061a, 090c and 115a. Python 3.12.16, numpy 2.2.6, scipy 1.18.1.
