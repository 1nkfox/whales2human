# T-2619 · Does a second male make slow clicks soon after the first? Undecided

Male sperm whales make *slow clicks*, loud ones, one every 5 to 8 seconds, thought to be a signal to other whales. The [README](../../README.md#discoveries-so-far) says that other whales do not answer them in kind ([T-2038](../../discoveries/slow-click-listeners.md)). We gave that sentence a harder test.

**It neither fell nor became firm.** When two males slow-click in one recording, they begin at most a minute apart in **18 of 56** recordings. Callers of different days, put on one clock, do so in **15.4** (chance .25). So there is no sign of an answer. But our rule for "not answered" was missed as well: up to **32%** of the second callers may still be answering within a minute.

Owner @NikitaZhidkov, with Claude Code (Opus 5.6). [Plan](../../experiments/slow-answers/plan.md) public in commit `16e9cdbd` before the score. Exploratory: the recordings had all been used before, by others and for other questions.

## Why the published test was not enough

It counts. Another whale slow-clicks in 13.2% of the recordings with a caller and in 14.3% of the recordings 15 to 45 minutes away. Our own program gives the same two numbers.

If males answer each other for half an hour, the recordings nearby belong to the same exchange. Then both shares rise and the difference stays zero. An answer cannot hide its timing, though: it comes soon after the call.

Only 63 recordings on 51 days have two callers. The part about answers rests on those, not on the 1,047 cases of the row, which belong to the other question, whether hunting whales go on.

## The test

| | Result | Rule |
| --- | --- | --- |
| Recordings with two callers whose beginnings we can see | 56, on 47 days | |
| Begin at most 60 s apart | **18** | |
| By chance | **15.4** | |
| As many by chance | p .25, and .40 without the week that helps most | at most .05 both: they begin together |
| As few if a third of the second callers answered | p .038, and .081 without the week that helps most | at most .05 both: not answered |
| **Verdict** | **undecided** | |

A third is the size the published rule was made to exclude. On made-up whales our rule finds it in 93% of studies, or 80% if close pairs are lost as often as we measured. If nobody answers, it says "together" in 2.1% and "not answered" in 71%.

A second program, with another way to get chance, finds 18 against 15.7, p .28.

## Also planned, without a vote

| | Seen | By chance | p |
| --- | ---: | ---: | ---: |
| Begin at most 30 s apart | 11 of 56 | 8.1 | .18 |
| Begin at most 120 s apart | 30 of 56 | 27.6 | .29 |
| Begins at most 60 s after the other has stopped | 14 of 56 | 13.1 | .44 |
| *Stop* at most 60 s apart (the mirror in time) | 15 of 56 | 15.3 | .58 |
| More than 40 degrees apart | 18 of 45 | 11.6 | .024 |
| Steadier bouts, 6 clicks or more | 6 of 24 | 6.5 | .67 |
| Years of the published test, 2022 and 2024 to 2025 | 13 of 38 | 10.3 | .20 |
| 2023 to 2024 | 5 of 18 | 5.1 | .61 |
| Chance from recordings with two callers only | 18 of 56 | 15.3 | .25 |

One row in nine has a small p. Without its best week it is .057, so the rule would not have passed there either. It is a lead at most, and the next section speaks against it.

## Tried to break it

Chosen after the score. We listened to the 56 recordings again with the published detector and found all 116 callers at the same moments ([output](../../experiments/slow-answers/after.txt)).

- **Are the callers real?** We moved every slow click by up to 2 s. A steady row should break, a row put together by chance often does not. In the 32 recordings where both rows broke in more than three quarters of the trials, **6** begin together against 8.9 by chance. In the 24 with a doubtful row it is **12** against 6.4. So the small surplus comes from the doubtful rows. Busy minutes, with many single clicks from several sides, may make such rows at one time.
- **Did they begin earlier, too faint to be listed?** With clicks of less than half the power let in, 34% of the callers begin earlier. Then 19 of 56 begin together against 15.3, p .16.
- **What decides between "undecided" and "not answered"?** How often the recorder loses one of two close callers. We cut real slow clicks out of one recording and added them to another. Close pairs were listed 0.86 times as often as pairs far apart (95% 0.68 to 1.04). The plan took the careful 0.75. With 0.86 the verdict would be "not answered", at most 27%. We keep the verdict of the plan.
- **One whale that moved, taken for two?** None of the 11 pairs 15 to 40 degrees apart begins together, 2.8 expected. Some of them may be one whale. That would hide answers a little.

## The recorder misses many callers

This matters for other work on these tables. A row of slow clicks that is listed in its own recording was listed in only 41 to 45% of the cases once it was added to another recording, whether or not the two rows overlapped. Slow clicks lie close to the limit of the detector. A whale without a listed bout may well have called. (Only the cut-out clicks were added, so part of the loss may come from the cutting.)

## What should change in the README

The row says: "Nor did others answer in kind, or swim towards him or away as a group." We propose:

> Others made slow clicks themselves no more often than in recordings 15 to 45 minutes away, and did not swim towards him or away as a group. Whether a second male begins soon after the first is not settled: 18 of 56 pairs began within a minute, against 15.4 by chance.

The first half of the row, that hunting whales go on, is not touched. @karasunokami tests it in [#2105](https://github.com/DenisSergeevitch/whales2human/pull/2105).

## What this cannot show

- Later answers, answers in another form, or from a whale the recorder does not hear.
- Who the callers are, how far apart they are, or whether one heard the other.
- The 32% is a share of *listed* second callers. If up to a third of the listed bouts are chance rows, as T-2038 says, the share of real callers could be about twice as large.
- One place, 2022 to 2025. The same males may return.

**Next test.** Two males with tags that record sound, or a second recorder of this kind with slow clicks. On made-up whales, about 100 recordings with two callers settle a share of a third: found in 88% of studies even if a quarter of the close pairs are lost, and "not answered" in 93% if nobody answers.

## Repeat it

From `experiments/slow-answers`, Python 3.12 with numpy 1.26.4, scipy 1.15.3, numba 0.61.2 and soundfile 0.13.1. The first four commands read only the tables in the repository.

```sh
python3 -I answers.py supply      # counts and the published shares
python3 -I answers.py worlds      # made-up whales, one minute
python3 -I answers.py score       # 18 of 56, 15.4 by chance, undecided
python3 -I check.py               # 18 of 56, 15.7 in shuffles
python3 -I overlap.py overlap.csv 36     # from the sound, about 5 GB streamed, not kept
python3 -I after.py audio && python3 -I after.py read     # about 3 GB streamed, not kept
```

Outputs: [counts](../../experiments/slow-answers/supply.txt), [made-up whales](../../experiments/slow-answers/worlds.txt), [score](../../experiments/slow-answers/score.txt), [all 56 cases](../../experiments/slow-answers/cases.csv), [all 116 callers](../../experiments/slow-answers/heard.csv).

Sound: University of New Hampshire and JASCO Applied Sciences, [AEON](https://doi.org/10.25921/3xxc-dy12), [S-AEONL](../../SOURCES.md#s-aeonl-aeon-slow-clicks). Tables: @abarsegov, T-2038.
