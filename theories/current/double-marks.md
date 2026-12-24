# T-2538 · Do clicks marked for two whales make sperm whales look as if they start together?

[#2538](https://github.com/DenisSergeevitch/whales2human/pull/2538) · @NikitaZhidkov with Claude Code (Opus 5.6) · 24 December 2026 · exploratory, reused recordings

**No. The joint starts stand.** Sperm whales talk in *codas*, short patterns of clicks. A tagged whale starts a coda about 2.5 times as often in the second after another whale starts one ([T-737](wearer-join.md)). With every click that is marked for both whales deleted, the ratio is **2.41 (2.00 to 2.89)** instead of 2.54.

**The fault looks harmless.** It seems to be two clicks of two whales, a few thousandths of a second apart, written down at one time. That moves a start by about a hundredth of a second at most.

**The lower number on T-737's page, 1.99, is too strict a correction.** It leaves out the 154 codas with a shared click. Leaving out as many codas *without* one lowers the ratio almost as far, to 2.06.

## Why we asked

[T-2524](https://github.com/DenisSergeevitch/whales2human/pull/2524) found that in about one overlapping pair of codas in five, one click is entered for both whales. Such a *double mark* ties two codas together in time. If one whale's click is written as the first click of the other's coda, a joint start appears that never happened. T-737 is the most used result here about two whales' codas, and it rests on the same table. Of its 2,353 codas of other whales **154 (6.5%)** share a click with the tagged whale. In 30 of them, and in 32 codas of the tagged whale, it is the first click.

## The test

The [plan, program and made-up worlds](../../experiments/double-marks/plan.md) were pushed in `d40a74d51`, before the score. The range is the widest of three: independent starts, one date left out, one whale left out.

| Table | Ratio | Known before? |
| --- | ---: | --- |
| As listed | 2.54 (2.05 to 3.14) | yes, T-737 |
| **Repaired:** every double mark deleted from *both* codas | **2.41 (2.00 to 2.89)** | no |
| **Dropped:** the 154 codas do not count | 1.99 (1.61 to 2.46) | 1.99 yes, its range no |
| As many *near misses* dropped | 2.06 (90% of draws 1.99 to 2.13) | no |

A near miss is a coda whose nearest click is 1 to 40 thousandths of a second from one of the tagged whale's, but not the same. Such codas run at the same time just as much, and they have no double mark.

**Verdict by the rule: stands.** It needed the repaired range wholly above 1.5 and the dropped range wholly above 1. The repair is too hard on purpose, since one of the two whales did click.

**Is the size inflated? Undecided.** Dropping double marks costs 3.5% more than dropping near misses (0.965). The plan called 0.97 or more "alike" and less than 0.93 "inflated".

## How large could a false result be?

In made-up worlds the other whales were moved in time, so that nothing ties them to the tagged whale. Then 154 double marks were planted. Medians of 200 worlds:

| Planted, with no real link | Ratio as listed | After dropping |
| --- | ---: | ---: |
| No fault | 1.06 | 1.02 |
| Two close clicks written as one | 1.05 | 0.77 |
| One whale's click also given to the other | 1.11 | 0.78 |
| All 154 codas are no whale at all | 1.33 | 1.01 |
| The same, and each is placed to look like a joint start | 1.71 | 1.04 |
| **The real table** | **2.54** | **1.99** |

**Even the worst case does not reach 2.54** (it stays below 1.94 in 97.5% of worlds). And dropping codas with a shared click pushes a harmless table from 1.05 down to 0.77. The reason is simple: a click can only be shared while both whales call, so this rule throws out joint starts first.

The rule said "stands" in 0 to 0.5% of worlds with no link and in 96 to 100% of worlds with one.

## What is the fault?

**The doubled clicks fit both codas.** We asked whether a coda looks more like the other codas of its tag *without* the click. This works for first and inner clicks, not for last ones.

| First and inner clicks | Fit better without |
| --- | ---: |
| Extra clicks we planted | 852 of 1,542 (55%) |
| True clicks | 110 of 1,418 (8%) |
| **Double marks** | **17 of 281 (6%)** |

If one whale's click had been given to the other as well, the last row would be nearer the first. Among doubled *first* clicks, which could make a false start, it is 4 of 53.

**No click is in excess.** Chosen after the score. We counted the codas with a click close to one of the tagged whale's, and did the same with her clicks moved by 60 to 400 thousandths of a second.

| Within | Real | Moved |
| --- | ---: | ---: |
| 1 ms | 154 | 25 |
| 5 ms | 185 | 113 |
| 10 ms | 231 | 201 |
| **20 ms** | **337** | **331** |
| **40 ms** | **502** | **491** |

There are too many at 1 ms and too few just beyond, and the sum is as expected. This is what comes out if clicks up to about 10 ms apart are written at one time. T-2524 saw the same balance in all pairs and warned that a balance can be an accident. Here it agrees with the check above, which does not use it. **We did not look at the sound**, which would settle it.

## Tried to break it

All chosen after the score ([program](../../experiments/double-marks/after.py), [output](../../experiments/double-marks/after.txt)).

- **Without 2 March 2015**, the day with most codas: repaired 2.39 (1.46 to 3.92), dropped 1.95 (1.10 to 3.43). The number holds. By our rule this part alone is **undecided**, because 1.46 is just below 1.5. The table as listed is no surer there (1.42 to 4.49). *This row was planned.*
- **Without any other date:** 2.36 to 2.50.
- **Other limits for a double mark:** the repaired ratio is 2.41 at 0.1 to 2 ms and 2.40 at 5 ms. At 20 ms it is 2.17, but then twice as many codas lose clicks, mostly real ones.
- **Repaired on one side only:** 2.47 and 2.46.
- **The old program of T-737** on a repaired table, with our own second search for double marks: 2.41, the same 961 starts and 255 joint ones.

## What this changes for other results

- **T-737:** 2.54 may be quoted without fear of this fault. The 1.99 is no cleaner estimate.
- **[T-865](lead-placebo.md)** asks whether a coda the whale has *heard* goes with its start more than one it has not heard yet. Without shared clicks that lead falls from 1.57 to 1.38. Without as many near misses it falls to 1.40 (chosen after the score). With the repair it is 1.51. So the fault does not explain that fall. The lead stays fragile for [other reasons](lead-placebo-interval.md).
- **[T-548](join-cycle.md)**, others starting after the tagged whale, uses the same strict rule (1.78). We did not test it again.
- **[T-2357](https://github.com/DenisSergeevitch/whales2human/pull/2357)**, starts within 0.15 s, had already left out codas with a shared click.

## Limits

- **This does not show that one whale answers another.** In the repaired table codas begun just *after* the tagged whale's start, which it cannot have heard, go with it too (1.87, against 2.81 for those begun before). Shared busy moments explain a good part of the ratio (T-737). Our made-up worlds have none, so they answer for this fault only.
- The verdict needed the dropped range too, and its middle, 1.99, was known. The new parts are the repair, the near misses, the made-up worlds and the fit of the clicks.
- The hint about size is weak: it finds the worst case in 63% of made-up worlds.
- 42 of 376 doubled clicks stand in codas we could not compare. Tag sw133b names no wearer and is out.
- Whether other codas were given to the wrong whale is a different question.
- 14 dates, all from Dominica and all used before. The same agent wrote the program and the checks. No person has checked this yet.

**Next test.** Take the 56 pairs with a doubled first click to the sound and see whether two clicks are there.

## Run it again

```sh
python3 -I experiments/double-marks/double_marks.py "$D" counts
python3 -I experiments/double-marks/double_marks.py "$D" worlds   # about 12 minutes
python3 -I experiments/double-marks/double_marks.py "$D" score    # 10 seconds
python3 -I experiments/double-marks/after.py "$D"
```

Python 3.11 or later with NumPy. `$D` holds [S19A](../../SOURCES.md#s19a-retagged-deployment) by Assayag, Gero, Paradise and Diamant, and [S01](../../SOURCES.md#s01-dominica-dialogues) by Sharma and colleagues for the dates. Both rest on recordings of the Dominica Sperm Whale Project. Expected output: [counts](../../experiments/double-marks/counts.txt), [worlds](../../experiments/double-marks/worlds.txt), [score](../../experiments/double-marks/output.txt), [later checks](../../experiments/double-marks/after.txt). The model and loader are @Takexito's T-737 program.
