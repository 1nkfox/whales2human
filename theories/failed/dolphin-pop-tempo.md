# T-2526 · Two male dolphins that pop together follow each other's tempo

**The released numbers do not show it when we look inside a train of calls.** A 2020 study found that two allied male bottlenose dolphins match the tempo of their threat calls, with a correlation of 0.91. When one male speeds up or slows down, the other changes with him at **+0.42**. Two males that take no notice of each other would give about +0.22, and as much as +0.42 in about 1 of 8 made-up tables.

**Most of the 0.91 comes from the way the calls are arranged.** The two males call in turn, A, B, A, B. Two trains can only go one for one if their tempo is about the same. Lone males laid over each other and kept only when they go one for one already give about **0.85**.

This does not show that the males ignore each other. Their average tempo is closer than we would expect, which we saw only after the score. The study is about dolphins, not sperm whales.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2526](https://github.com/DenisSergeevitch/whales2human/pull/2526) · 24 December 2026 · [plan, public before the score](../../experiments/dolphin-pop-tempo/plan.md) · [output](../../experiments/dolphin-pop-tempo/output.txt)

## The finding we tested

Allied males herd a female together and threaten her with *pops*: short low sounds, about ten a second, in a row called a *train*. [Moore, Connor, Allen, Krützen and King (2020)](https://doi.org/10.1098/rspb.2019.2944) told two males apart by the direction of the sound in 21 trains. They compared the time from pop to pop in one male with that in the other, and wrote that males "actively match" each other's tempo. They released their tables and program, which made this check possible.

If one animal's sound set the timing of another's, that would be this project's question answered in a toothed whale. The authors note themselves that they did not test how the single pops of the two males are placed against each other.

## Result

21 trains, 96 pairs of intervals, five pairs of males. "Following" is the correlation after each male's average in the train is taken away.

| Compared with males that take no notice | Following: real | Chance, middle | Chance, 95% point | p |
| --- | ---: | ---: | ---: | ---: |
| Lone males, one for one | +0.42 | +0.22 | +0.51 | .11 |
| Males of other shared trains, one for one (19 trains) | +0.45 | +0.21 | +0.45 | .052 |
| Lone males, same number of pops in the same time | +0.42 | +0.17 | +0.49 | .10 |

By the rule fixed before the score this is **not shown**. The second row comes close to the line.

One dolphin was not taken for two: in 15 of 17 longer trains the direction jumps back and forth as two animals would make it.

**What the test can see.** On made-up dolphins it never said "follow" when there was nothing (3,000 tables). If male 2 takes 70% of male 1's changes, it says "follow" in 83% of tables and "not shown" in 3%. At 30% it says "follow" in only 8%. So close following of every change is unlikely here, weak following is open.

## The published chance level

The paper set each male against random trains of lone males with as many pops. That leaves out that the two go one for one. The released program also lays out the random intervals in another order than the real ones: by place in the train instead of train by train. This makes chance look narrower than it is. Put in step, two of the four pairs of males stay significant:

| Pair | Trains used | r | p as released | p in step |
| --- | ---: | ---: | ---: | ---: |
| RR | 7 | +0.91 | .0001 | .0001 |
| SB | 3 | +0.62 | .0001 | .027 |
| KS | 3 | +0.72 | .001 | .17 |
| PB | 2 | +0.72 | .004 | .26 |

The fifth pair, AC, has one train and showed no match in the paper either. The p of PB in the released program is also read from the results of KS, which changes little. We ran our own copy of the program, not the original in R.

## What speaks for the authors

All of this was chosen after the score, among many looks ([output](../../experiments/dolphin-pop-tempo/posthoc.txt)).

- **The average tempo of the two males differs by 5%.** Going one for one alone would leave 10 to 12% (p below .01 in all three comparisons). Partners taken from other trains of the same two males differ by 12% (p .0002).
- **The slow trend of a train agrees**, r = 0.75 against about 0.1 (p .003 to .01). Our planned test is nearly blind to this: when made-up males share the whole trend and nothing else, it says "follow" in only 25% of tables. So "not shown" is about quick changes from pop to pop.
- **They go one for one more often than two trains laid over each other at random**, 95% of steps against 83%. But clear trains may have been picked for that.

What speaks against:

- Without the pair RR, 10 of the 21 trains, the closer average is no longer clear (p .14 and .19 with one-for-one partners).
- If the authors kept trains in which no two pops come nearer than 20 to 30 ms, chance trains agree more too, and the closer average weakens to p .04 to .24.

So some matching of the overall tempo is plausible, and not established here.

## A mistake in our plan

The plan said that we would call the 0.91 useless as evidence if at least 5% of one-for-one tables reach it. Our program did more than the plan said: it also asked that the last two pops be close together. With that line 10% of tables reach 0.91, without it 4%. **So this statement does not stand, and we do not make it.** The verdict above does not depend on it: following gives p .12 both ways, and the rule rests on the third row of the table. Our second program found the slip.

## What to keep

- **When two callers take turns one for one, their tempo agrees by itself.** This holds for clicks and codas of sperm whales too. Compare with pairs that also go one for one.
- **Take away each train's average before you speak of following.**
- **What would settle it:** directions for the other 151 or so trains of two males. The array recorded them, but the released table does not say which male popped.

## Limits

- 21 trains of five pairs of males, almost half from one pair.
- We do not know how the 21 trains were chosen from 172.
- Even clear following would not tell listening from a common cause, such as a female that turns away.
- The paper's other finding, that three pairs start and stop trains together, is not tested.

## Replay

The files are in the [Zenodo copy](https://zenodo.org/records/4943486) of the Dryad set [10.5061/dryad.r2280gb9h](https://doi.org/10.5061/dryad.r2280gb9h), CC0. We need the three in [inputs.sha256](../../experiments/dolphin-pop-tempo/inputs.sha256). Python 3.10 or later, nothing else.

```sh
python3 -I experiments/dolphin-pop-tempo/score.py --data DIR             # 4 s, the result
python3 -I experiments/dolphin-pop-tempo/score.py --made-up --data DIR --trials 1000   # about 10 min
python3 -I experiments/dolphin-pop-tempo/posthoc.py --data DIR           # about 3 min
python3 -I experiments/dolphin-pop-tempo/check.py DIR                    # a second program
```

The second program, by the same agent, reads the workbook instead of the table and orders the pops in time. It gives the same r and following, p .10 for following, and the same two pairs in step. No person has checked this.
