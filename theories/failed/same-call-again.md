# T-2637 · After a call that nobody answered, does a sperm whale give the same call again?

**No more often than after an answered one, and no less often either.** Tagged whales gave the same type of call again in 459 of 568 cases (81%) when no other whale had called in between, and in 492 of 615 (80%) when one had. With other differences evened out the gap is **+0.9 points** (−5.9 to +7.7 over the dates). By the rule fixed before the score this is a *no* for a difference of 10 points. **A difference of 5 points or less stays open.**

A *coda* is a short pattern of clicks, and here "call" means coda. The whale that carries the tag is the *wearer*, so we know which codas are hers.

@NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2637](https://github.com/DenisSergeevitch/whales2human/pull/2637) · 24 December 2026 · exploratory, on recordings used here before · [plan, public before the score](https://github.com/NikitaZhidkov/whales2human/blob/2eb9c2bc284ed4bd33416c469f2781bda736b1c5/experiments/same-call-again/plan.md)

## Why ask

A caller that wants an answer behaves differently when none comes. Orangutans repeat a gesture that was half understood and drop one that failed ([Cartmill and Byrne 2007](https://doi.org/10.1016/j.cub.2007.06.069)). Japanese macaques call again and change the call ([Koda 2004](https://doi.org/10.1163/1568539042729685)). So we allowed both directions: *the same again* or *another form*.

Whether a whale **stops** when nobody answers was asked in [T-1317](unanswered.md), with no sign of it. Whether she **repeats** was asked in [T-1074](../current/silent-repeat.md), which was left with 33 calls and undecided. We asked that second question again with 1,183 pairs, its dates included.

## Result

Data: [S19A](../../SOURCES.md#s19a-retagged-deployment), 21 tags, 14 dates of 2014 to 2016 off Dominica. A pair is two codas of the wearer in a row with at most 30 s of silence between them.

| | Points of repeat rate | p |
| --- | ---: | ---: |
| **Nobody called between the two codas** (planned) | **+0.9** | .40 |
| The same, one coda earlier | +0.3 | |
| The same, one coda later | −1.6 | |
| Middle minus the two neighbours (planned) | +1.5 | .43 |
| Middle, without 2 March 2015, which holds a third of the pairs | −1.2 | |

For p, the calls of the others were moved in time within each session. By that comparison chance alone gives ±3.9 points. The days differ more than that, so the range over dates (±6.8) is the one to trust.

<details><summary>By date</summary>

| Date | Same type, unanswered | Same type, answered | Effect without this date |
| --- | ---: | ---: | ---: |
| 2014-04-16 | 25/45 | 19/30 | +2.8 |
| 2014-04-24 | 8/10 | 11/13 | +1.1 |
| 2014-04-29 | 25/25 | 8/9 | +1.1 |
| 2015-03-02 | 109/139 | 182/240 | −1.2 |
| 2015-03-19 | 25/45 | 36/44 | +2.0 |
| 2015-03-26 | 75/86 | 81/99 | −0.2 |
| 2015-03-31 | 86/94 | 50/55 | +0.8 |
| 2015-04-01 | 34/36 | 37/41 | +0.8 |
| 2015-04-07 | 2/5 | 6/8 | +1.6 |
| 2015-04-10 | 30/33 | 35/41 | −0.5 |
| 2016-04-12 | 16/21 | 11/18 | +0.3 |
| 2016-04-24 | 1/1 | 5/5 | +0.9 |
| 2016-05-12 | 18/21 | 4/4 | +0.9 |
| 2016-05-13 | 5/7 | 7/8 | +1.0 |

</details>

Left out: 101 pairs with a coda credited to two wearers and 33 more than 30 s apart.

## What the test can see

Before the score we planted effects while the others' calls were moved in time. A true 10 points was found in 88 to 89% of trials, 8 points in 70%, 5 points in a third. With no effect the test said *same again* or *another form* in 4%. **With a true 5 points it says "no" in almost half of the trials, so our *no* is about 10 points only.** Whales change type in 20% of pairs, so 10 points would be a large part of that.

## Trying to break it (chosen after the score)

| Check | Points |
| --- | ---: |
| Second program without shared code, like compared with like | +1.0, p = .63 |
| Same number of clicks instead of same type | +2.3 (−4.1 to +8.7), p = .08 |
| Pairs up to 15 s apart, up to 60 s apart | +2.2, +0.8 |
| Silence in classes as well | +0.7 |
| First coda is `1+1+3`, the most common type | −0.3 (−9.0 to +8.4) |
| First coda is another type | +5.5 (−3.1 to +14.2), p = .13 |

- **Answers that stand alone are few.** In 511 of the 615 answered pairs one of her two codas overlaps another whale's coda. In the 104 others she repeated in 85%, and in 81% of the 300 unanswered pairs without overlap. So the claim "after a clear answer" rests on 104 cases.
- **Longer without an answer.** After three or more calls in a row without an answer she repeated in 167 of 193 (87%), after one or two in 292 of 375 (78%). This is a raw count without any correction, seen after the score. A steady run of one type would look the same.
- **Other tags lean the other way.** In May 2018 ([S04](../../SOURCES.md#s04-may-recordings), three tags, two dates) the table has no types, only clicks. The number of clicks stayed the same in 97 of 142 unanswered pairs (68%) and in 109 of 138 answered ones (79%). Like compared with like this is −6.4 points, p = .20. It fits chance, and it also fits a change of form too small for this test. It is not a confirmation of the *no*.

## Limits

- *Unanswered* means that the table lists no other coda. Far and faint calls are missed, which hides a difference.
- A call in between need not be an answer to her. We do not know who made it or whether she heard it.
- The recordings, and part of the pairs, are those of T-1074. This is a stronger reading of the same tags and no independent repeat.
- Same type is not the same call. Loudness was not measured here. [T-1616](../current/louder.md) could not settle it for calls in company.

## What to preserve

On these tags the missing answer has now left no clear mark on whether she stops, on the length of her next coda ([T-1055](reply-shortening.md)) or on its type. That does not show that codas are not meant for a listener. A whale may simply call in long runs, answered or not.

**Next decisive test.** Tags on both whales of a pair, on dates never used here, with the program unchanged. To see 5 points instead of 10 it takes about four times as many pairs.

## Replay

Python 3.11+ and NumPy, `may.py` needs xlrd. `TABLE` is the S19A table named in the plan. [Outputs](../../experiments/same-call-again/).

```sh
python3 -I experiments/same-call-again/score.py TABLE --census
python3 -I experiments/same-call-again/score.py TABLE --score
python3 -I experiments/same-call-again/check.py TABLE
python3 -I experiments/same-call-again/posthoc.py TABLE
python3 -I experiments/same-call-again/may.py FOLDER_S04
```
