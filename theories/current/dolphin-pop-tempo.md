# T-2526 · Do two male dolphins that pop together follow each other's tempo?

**Not settled.** A 2020 study found that two allied male bottlenose dolphins match the tempo of their threat calls, with a correlation of 0.91. We asked whether one male changes his tempo when the other does, inside a train of calls. By the rule fixed before the score this is **not shown**: +0.42, where two males that take no notice of each other would give about +0.22, and rarely more than +0.51.

**That answer hangs on one interval out of 96.** It is twice as long as its neighbours and looks like one missed call. With the missing call put back, the value is **+0.53** and the same rule says **undecided**. It never says that they follow.

**Much of the 0.91 comes from the way the calls are arranged.** The males call in turn, A, B, A, B. Two trains can only go one for one if their tempo is about the same. Lone males laid over each other and kept only when they fit together already give **0.76 to 0.87**. The real 0.91 is still higher than that in two of our three comparisons.

This does not show that the males ignore each other. The study is about dolphins, not sperm whales.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2526](https://github.com/DenisSergeevitch/whales2human/pull/2526) · 24 December 2026 · [plan, public before the score](../../experiments/dolphin-pop-tempo/plan.md) · [output](../../experiments/dolphin-pop-tempo/output.txt) · [replay](../../experiments/README.md#dolphin-pop-tempo)

## The finding we tested

Allied males herd a female together and threaten her with *pops*: short low sounds, about ten a second, in a row called a *train*. [Moore, Connor, Allen, Krützen and King (2020)](https://doi.org/10.1098/rspb.2019.2944) told two males apart by the direction of the sound. In 21 trains they compared the time from pop to pop in one male with that in the other, and wrote that males "actively match" the tempo. They released their tables and program, which made this check possible.

If one animal's sound set the timing of another's, that would be this project's question answered in a toothed whale.

**The doubt is not new.** The paper's published review history, linked from the article page, shows it. One reviewer called the claim of active synchronization "a bit strong", because the match "could also be driven by correlated structure in the sequences themselves". Another saw "loose co-occurrence". The authors then compared with lone trains of the same number of pops. What we add is that the two trains must also go one for one. We did not find this point in the parts of the review we could read.

## Result

21 trains, 96 pairs of intervals, five pairs of males. *Following* is the correlation after each male's average in the train is taken away: when one speeds up, does the other?

| Compared with males that take no notice | Following: real | Chance, middle | Chance, 95% point | p |
| --- | ---: | ---: | ---: | ---: |
| Lone males, one for one | +0.42 | +0.22 | +0.51 | .11 |
| Males of other shared trains, one for one (19 trains) | +0.45 | +0.21 | +0.45 | .052 |
| Lone males, same number of pops in the same time | +0.42 | +0.17 | +0.49 | .10 |

The published number against the same three:

| Compared with | r: real | Chance, middle | p |
| --- | ---: | ---: | ---: |
| Lone males, one for one | 0.91 | 0.87 | .11 (.04 [with the rule as the plan words it](#mistakes-we-found)) |
| Males of other shared trains, one for one | 0.91 | 0.77 | .007 |
| Lone males, same number of pops in the same time | 0.91 | 0.76 | .007 |

So much of its size is built in, but not all of it.

## One interval decides

Found by the reviewer after the score. In train 14 (pair RR) male 2 makes seven intervals. Six last 0.060 to 0.065 s, the second lasts 0.120 s. This train holds 36% of all the changes of male 2.

| How the interval is treated | Following | p in the three comparisons | Fixed rule |
| --- | ---: | --- | --- |
| **As released, planned** | +0.42 | .11, .052, .10 | **Not shown** |
| Missed pop put back | +0.53 | .04, .006, .03 | Undecided |
| Interval halved | +0.54 | .03, .005, .04 | Undecided |
| This pair of intervals cut out | +0.54 | .03, .005, .03 | Undecided |
| Whole train left out | +0.54 | .04, .008, .03 | Undecided |

Leaving out the only train of the pair AC also gives "undecided". Leaving out any other train does not change the answer.

Three things speak for a missed pop:

- An interval over 1.6 times the middle one occurs in only 2 of 279 trains of lone males.
- The two released sheets disagree about this male in this train: the table has seven intervals, the directions only seven pops, which make six. The other nine trains of this pair agree.
- If the two go one for one, a pop in the middle of the long interval would fall within 7 ms of a pop of male 1. It could hide behind it. The authors note such a hidden pop themselves, in a train of another pair.

It may still be a real pause. The recording of this train would tell.

## What the test can see

On [made-up dolphins](../../experiments/dolphin-pop-tempo/made-up.txt) it never said "follow" when there was nothing (3,000 tables). In the tables where male 2 follows, both males have the same average tempo.

| Male 2 takes this share of male 1's changes | Middle value of following | "Follow" | "Not shown" |
| ---: | ---: | ---: | ---: |
| 0% | +0.21 | 0% | 86% |
| 30% | +0.44 | 8% | 50% |
| 50% | +0.62 | 47% | 13% |
| 70% | +0.77 | 83% | 3% |

**So +0.42 is what we would expect if male 2 took about 30% of male 1's changes.** Half is not excluded: it gives +0.42 or less in 11% of tables. A share of 70% gives that in 2% of tables, but +0.54 or less, our value without the odd interval, in 5%.

One dolphin was not taken for two: in 16 of 18 longer trains the direction jumps back and forth as two animals would make it.

## The published chance level

The released program lays out the random intervals in another order than the real ones: by place in the train instead of train by train. This makes chance look narrower than it is. Put in step, two of the four pairs of males stay significant:

| Pair | Trains used | r | p as released | p in step |
| --- | ---: | ---: | ---: | ---: |
| RR | 7 | +0.91 | .0001 | .0001 |
| SB | 3 | +0.62 | .0001 | .027 |
| KS | 3 | +0.72 | .001 | .17 |
| PB | 2 | +0.72 | .004 | .26 |

The fifth pair, AC, has one train and showed no match in the paper either. The p of PB in the released program is also read from the results of KS, which changes little. We ran our own copy of the program, not the original in R.

## What speaks for the authors

All of this was chosen after the score, among many looks ([output](../../experiments/dolphin-pop-tempo/posthoc.txt)).

- **The average tempo of the two males differs by 5%.** Going one for one alone would leave about 10% (p below .01). Partners taken from other trains of the same two males differ by 12% (p .0002).
- **The slow trend of a train agrees**, r = 0.75 against about 0.1 (p .003 to .01). Our planned test is nearly blind to this: when made-up males share the whole trend and nothing else, it says "follow" in only 25% of tables. So it speaks only about quick changes from pop to pop.
- **They go one for one more often than two trains laid over each other at random**, 95% of steps against 83%. Going one for one may itself be the coordination. Two lone trains do it to the end in 14% of random pairs at six intervals and 3% at thirteen.

The first two points stay without the odd train ([follow-up](../../experiments/dolphin-pop-tempo/followup.txt)).

What speaks against:

- **The trains may have been picked for going one for one.** The authors describe the table as "the alternating intervals produced by two males in a coordinated display", and only pops "with a high signal-to-noise ratio" were located. That weakens the third point above. It also makes one-for-one pairs the fair comparison.
- Without the pair RR, 10 of the 21 trains, the closer average is no longer clear (p .14 and .19 with one-for-one partners).
- If trains were kept only when no two pops come nearer than 20 to 30 ms, chance trains agree more too, and the closer average weakens to p .04 to .24.

So some matching of the overall tempo is plausible, and not established here.

## Mistakes we found

Corrections of 24 December 2026, after the score. The first output stays as it was.

- **A line too many.** The plan would have called 0.91 useless as evidence if at least 5% of one-for-one tables reach it. Our program also asked that the last two pops be close together. With that line 10% reach it, without it 4%. **We do not make this statement.** The verdict is the same both ways. In the second row of the first table p becomes .04 to .06, still short of the 97.5% line the rule asks for.
- **Two trains joined.** The sheet of directions lacks a row between two trains, and our program read them as one. Split, 16 of 18 longer trains show two animals, not 15 of 17.
- **Page moved.** Its first version stood among the failed theories, called following "not shown" without naming the odd interval, and said that *most* of the 0.91 comes from the arrangement.

## What to keep

- **When two callers take turns one for one, part of the match in tempo comes for free.** Compare with pairs that also go one for one. The same caution should apply to clicks and codas of sperm whales. We did not test them.
- **Take away each train's average before you speak of following**, and look for doubled intervals first.

**What would settle it:** the recording of train 14, and directions for the other 151 or so trains of two males. The array recorded them, but the released table does not say which male popped. A new test should also plan for the average tempo and the slow trend.

**It fails** if on those trains following stays at the level of one-for-one strangers once doubled intervals are checked by ear.

## Limits

- 21 trains of five pairs of males, almost half from one pair.
- The exact rule by which 21 trains were chosen from 172 is unknown.
- Even clear following would not tell listening from a common cause, such as a female that turns away.
- The paper's other finding, that three pairs start and stop trains together, is not tested.

## Checks

One agent did the study. [A second program](../../experiments/dolphin-pop-tempo/check.py) of its own reads the workbook instead of the table and gives the same r and following. Another agent of the same model then wrote [a recount from the plan alone](../../experiments/dolphin-pop-tempo/review_check.py) and found the odd interval ([output](../../experiments/dolphin-pop-tempo/review_check.txt)). No person has checked this.

Data: [S2526P](../../SOURCES.md#s2526p-dolphin-pops), CC0.
