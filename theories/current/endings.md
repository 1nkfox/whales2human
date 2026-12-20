# T03 · Who decided that the call ended?

**Question.** Does the slowdown in [W01](../../discoveries/closing.md) predict a genuine ending, or does it partly anticipate how researchers draw a boundary around a run of clicks?

This is a good first project for someone who has access to a new, independently annotated collection. The [fourth-click result](../../discoveries/fourth-click.md) is vulnerable to the same problem when two voices overlap.

## Proposed test

Use the [100 ms rule](../../discoveries/closing.md#try-it-by-ear-or-by-hand) unchanged. Find a separate recording with enough sound after the supposed ending to establish whether another click belongs to the same train. Keep a second annotator blind to the rule and existing boundary. Record uncertainty, overlap and plausible echoes. If a click cannot be assigned, show the range of scores over the plausible readings.

Compare with calls at the same click number, elapsed time and initial pace. Repeat the comparison leaving out sequences whose available recording length forces a success. Report eligible starts, abstentions, scored forecasts, matched cases and independent dates. A large raw fraction can be uninformative if the comparison calls also stop.

**What would change our minds?** Losing the advantage over matched calls on independently marked recordings would weaken the interpretation of a biological ending cue. A consistent advantage across recording teams would strengthen the structural claim. [Exactly one click left](../failed/one-click-left.md) has already failed as a general rule.

## First check on existing annotations

[@pafs](https://github.com/pafs) · [PR 149](https://github.com/DenisSergeevitch/whales2human/pull/149) · [plan](../../experiments/endings-followup-plan.md) committed before scoring · sensitivity check on the Dominica development dates, not confirmation.

If a W01 ending were a cut through one continuing train, the same whale label should often resume soon after the annotated last click. Of 54 matched forecasts, 43 had a documented follow-up for the forecast and at least one peer. After **0 of 43** did it resume within 0.3 s, against **0.00** expected from the same peers. At 0.5 s the count was **2 of 43** against **1.50**. Forecast endings and peer endings were followed after median gaps of 2.9 s and 3.1 s. Seven of 74 forecasts had no later call by the same label in their file. Within two clicks held for 65 of the 67 forecasts that had one.

By the plan this weakens the tight-cut explanation, but the 0.3 s window could not discriminate. In a later look at the whole file, all 13 dates included, no same-label pair among 3,429 was closer than 0.3 s, while a different label started within 0.3 s of a call's end 138 times. So the table records tight follow-ups, just never for the same label. Whether that reflects whales or a merge rule in the annotation cannot be settled here. The track still needs an independently annotated recording.

```sh
python3 -I experiments/endings_followup.py --dominica "$D/S01/sperm-whale-dialogues.csv"
```

## Second check (withdrawn): birth-encounter labels are not callers

[@pafs](https://github.com/pafs) · [PR 149](https://github.com/DenisSergeevitch/whales2human/pull/149) · [plan](../../experiments/endings-floor-plan.md) committed before any S05 interval was computed.

**Correction.** [#159](https://github.com/DenisSergeevitch/whales2human/pull/159) shows that S05's `SegmentWhale` can be rebuilt from timing alone: a call gets 1 when no earlier call is still active, otherwise one more than the highest active number. Rerunning that rule recovers 5,730 of 5,731 S05 labels but only 1,470 of 3,840 S01 `Whale` labels. Consecutive same-label calls in S05 are therefore consecutive calls in one overlap layer, from any whale, not one whale resuming. The S05 counts below measure how soon the next non-overlapping call starts and cannot be set against the S01 same-caller floor. The tables also differ in encounter, dates and recording context, as [@RenatBogdanov](https://github.com/RenatBogdanov) noted in review. This check no longer says anything about the cause of the S01 floor, which is open again. [#104](https://github.com/DenisSergeevitch/whales2human/pull/104) first questioned the labels.

The [birth encounter](../../SOURCES.md#s05-birth-encounter) records the same population on one hydrophone, and the paper reports its calls came from an automated coda annotator. There **524 of 5,628** same-label pairs (9.31%) restart within 0.3 s, against **0 of 3,429** in S01. The plan's 1% rule classified this as pointing to the S01 annotation, which the correction above withdraws. With any label, 10.74% of S05 pairs and 3.82% of S01 pairs fall in that window.

An exploratory look after scoring: in 427 of the 524 tight S05 pairs, the gap between the calls is shorter than the larger of the earlier call's last internal gap and the next call's first, and the median tight gap (0.145 s) matches the median last internal gap (0.142 s). The interval is not unusually long next to those gaps. Timing alone does not distinguish a segmentation split from two closely chained calls, which after the correction above may come from different whales.

```sh
python3 -I experiments/endings_floor.py --dominica "$D/S01/sperm-whale-dialogues.csv" --birth "$D/S05/Haifa_annotations.csv"
```

## Third check: W01 on the birth encounter without quickly followed calls

[@pafs](https://github.com/pafs) · [PR 149](https://github.com/DenisSergeevitch/whales2human/pull/149) · [plan](../../experiments/endings-rescore-plan.md) committed before any forecast was linked to a boundary.

Of 96 eligible birth-encounter calls, 12 end at a suspect boundary, where the next call in the same overlap layer starts within 0.3 s. After the correction to the second check, that flags calls quickly followed by another call from any whale, not split trains. Eight of them are forecasts. All eight succeed as annotated and all eight fail under the worst-case reading that the train continues.

| Reading | Within two | Matched | Expected | Advantage per case |
| --- | ---: | ---: | ---: | ---: |
| As annotated | 79 / 84 | 72 / 76 | 42.17 | 0.39 |
| Suspect calls excluded | 71 / 76 | 64 / 68 | 32.33 | 0.47 |
| Suspect trains merged | 71 / 84 | 64 / 76 | 42.17 | 0.29 |

By the plan **W01 holds on S05**: with suspect calls excluded, 93% fall within two and the advantage over matched peers grows. Even the worst-case merged reading keeps 85% and an advantage of 0.29. Under this end-only sensitivity, eight as-annotated successes become misses when merged; the effect of calls whose starts follow a quick predecessor is untested. The plan added one click too many in the merged reading; [@RenatBogdanov](https://github.com/RenatBogdanov) caught it in review, and the corrected count gives the same scores because every suspect forecast's next call has at least four clicks. It is one encounter, and the label carries no caller identity. [@RenatBogdanov](https://github.com/RenatBogdanov) asked for both narrowings in review.

```sh
python3 -I experiments/endings_rescore.py --birth "$D/S05/Haifa_annotations.csv"
```

[Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
