# T-532 · Does the tag wearer prolong a coda that another whale starts calling into?

**Verdict: inconclusive (exploratory, reused recordings).** When another voice started a
coda while the tag wearer's coda was still running, the wearer's chance of stopping at each
further click hardly changed once its own click count so far, its current gaps and the
length of its own previous coda were taken into account. The fitted odds ratio on stopping
was **0.93** (date jackknife **0.71–1.23**). Rotated cues gave values as low as this 41% of
the time (p 0.41), and adding the cue did not improve held-out forecasts (−0.00010 nats per
click). The interval does not quite exclude a 25% prolongation (frozen bound 0.75), so the
test neither supports nor refutes the idea.

Owner @Takexito · [#532](https://github.com/DenisSergeevitch/whales2human/pull/532) ·
[frozen plan](../../experiments/prolong-plan.md) · [scorer](../../experiments/prolong.py) ·
[independent checker](../../experiments/prolong_check.py)

## What was asked

Many animals lengthen a signal when another signal overlaps it. A sperm whale coda is a
short pattern of clicks. Its click count is mostly fixed by the coda type, but some types
vary in length, and [W04](../../discoveries/fourth-click.md) shows that the length can be
partly forecast from the coda's own opening. The question here: once another whale's coda
has begun during the wearer's coda, does the wearer keep clicking longer than it otherwise
would?

- **Prediction time:** each click k of a running wearer coda.
- **Caller:** any annotated non-wearer voice on the wearer's tag
  ([S19A](../../SOURCES.md#s19a-retagged-deployment)).
- **Recipient:** the tag wearer (`Focal` = 1).
- **Cue:** another voice's first click arrived after the wearer's first click and at or
  before click k.
- **Outcome:** click k was the last one (stop) or another click followed.
- **Baseline:** click index, the gap just completed and its ratio to the first gap, whether
  k equals or exceeds the length of the wearer's own previous coda (within 120 s), whether
  the wearer started into others' calling, and the others' activity in the minute before.
- **Predicted direction:** a lower stop chance after entry (negative β_z). An earlier stop
  would be the reverse direction, not support.

## Result

All numbers come from `python3 -I experiments/prolong.py "$D" --rotations 199 --jobs 3`.

| Quantity | Value |
| --- | ---: |
| Wearer codas (candidates) | 1,423 |
| Excluded: cross-tag duplicate (target) | 281 |
| Excluded: cross-tag duplicate in the last 60 s (history) | 82 |
| Excluded: missing gaps / wearer self-overlap / shared onset click | 1 / 0 / 24 |
| Retained codas | 1,035 (5 lose every step to the overlap screen, so 1,030 contribute) |
| Steps (coda × click) | 5,022; 129 abstain (ambiguous overlap), 0 abstain (flag after onset), **4,893 retained** |
| Stops | 983 |
| Cue steps / codas with a cue step | **908 / 260** |
| Raw stop rate, cue vs no cue | 229/908 (25.2%) vs 754/3,985 (18.9%) |
| β_z (full fit), odds ratio on stopping | −0.068, **0.934** |
| Date jackknife 95% interval of the odds ratio | 0.711–1.228 |
| Held-out gain (leave one date out) | −0.00010450 nats per step |
| Scored dates (≥ 20 cue steps) with positive gain | 3 of 8 |
| Rotation null (199 within-cluster rotations of the other voices) | mean β −0.024; p_pred 0.41, p_rev 0.60 |
| Dominant date 2015-03-02 (sw061b, 426 of 908 cue steps) removed from training | β_z +0.018 (odds ratio 1.02), gain on the rest −0.00039 |

The raw stop rate is **higher** after an entry. That is expected without any response:
entries need time to happen, so cue steps sit at later clicks (most at clicks 3 to 5), where
codas end anyway. With click index and the wearer's own previous length held fixed, the
difference almost vanishes.

### Breakdown by date

| Date | Retained codas | Steps | Cue steps | Codas with a cue | Stops at cue | Stops without cue | Held-out gain |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 84 | 354 | 52 | 20 | 19/52 | 63/302 | −0.00105 |
| 2014-04-24 | 29 | 114 | 28 | 10 | 9/28 | 19/86 | +0.00019 |
| 2014-04-29 | 4 | 16 | 0 | 0 | 0/0 | 4/16 | −0.00014 |
| 2015-03-02 | 394 | 2,114 | 426 | 103 | 92/426 | 285/1,688 | −0.00005 |
| 2015-03-19 | 66 | 293 | 31 | 10 | 10/31 | 55/262 | +0.00011 |
| 2015-03-26 | 196 | 853 | 200 | 64 | 52/200 | 131/653 | +0.00005 |
| 2015-03-31 | 61 | 258 | 23 | 8 | 8/23 | 52/235 | −0.00003 |
| 2015-04-01 | 21 | 141 | 7 | 2 | 2/7 | 19/134 | +0.00008 |
| 2015-04-07 | 15 | 63 | 1 | 1 | 1/1 | 13/62 | +0.00014 |
| 2015-04-10 | 69 | 311 | 57 | 18 | 14/57 | 49/254 | −0.00016 |
| 2016-04-12 | 47 | 205 | 54 | 13 | 13/54 | 32/151 | −0.00014 |
| 2016-04-24 | 7 | 14 | 2 | 1 | 1/2 | 6/12 | +0.00199 |
| 2016-05-12 | 21 | 86 | 19 | 6 | 6/19 | 14/67 | −0.00075 |
| 2016-05-13 | 16 | 71 | 8 | 4 | 2/8 | 12/63 | −0.00050 |

The script also prints the same table by tag. Counts are cases (codas and clicks), not
animals. sw061b alone holds 426 of the 908 cue steps and 103 of the 260 entered codas.

### Sensitivity (frozen in the plan, not used for the verdict)

| Variant | Cue steps | Odds ratio on stopping | Held-out gain |
| --- | ---: | ---: | ---: |
| Without sw061b (training and test) | 482 | 1.018 | −0.00039 |
| Entry counted only once 2 of its clicks have arrived | 549 | 1.400 (post hoc date jackknife 1.054–1.859; rotation p_rev 0.115) | −0.00009 |
| Entry within the last 1 s only | 866 | 0.835 | +0.000003 |
| Codas with any entering click within 5 ms of a wearer click dropped (absorption check; 48 codas) | 766 | 0.985 | −0.00027 |

The variants point in both directions. An entry heard for at least two clicks goes with
**earlier** stopping (1.40), and a very recent entry goes with later stopping (0.84). Choosing one
of them now would be selecting a rule from the same examples.

**Post hoc, after review by @siriusfreak.** The plan fitted no uncertainty for the variants.
We have now computed one for the 2-click cue with the frozen date jackknife and the frozen
199 rotations (same seed and draw order), using
[`prolong_review.py`](../../experiments/prolong_review.py). Its date jackknife interval is
**1.054–1.859**, which excludes 1 in the reverse direction (earlier stopping). The rotation
null does not support it: mean rotated β +0.041, p_rev 0.115 (p_pred 0.89). Under the frozen
rule a reverse result needs p_rev ≤ 0.05, so even as a primary cue this variant would not
count as a reverse-direction refutation. It is a sensitivity variant, not the verdict. The
two uncertainty measures disagree here; the rotation null, which keeps each tag's timing
structure, is the frozen test of direction.
(Earlier version of this paragraph: "We did not fit uncertainty for these variants and draw
no conclusion from them.")

## Cross-view duplicates

The same coda can appear on two tags recorded on the same day. We flagged both copies when a
wearer row and a row on another tag of that date had equal click count and every gap
within 2 ms. That flagged 457 rows (281 of them wearer rows). The rule removed **363 of
1,423** candidate codas: 281 as flagged targets and 82 because a flagged row lay in the
preceding 60 s. No step was cut by a flagged row starting after the onset. Flagged rows never
count as a cue.

## Independent check

A separate agent wrote [`prolong_check.py`](../../experiments/prolong_check.py) from the
frozen plan alone, without reading the scorer. It has its own CSV reader, exact `Fraction`
times, its own selection loop and its own Newton solver for the same penalized
objective (same features, penalty λ = 1, loss, rotation seed and draw order). It
reproduced all 1,423 case dispositions, the 5,022 steps and abstentions, and the
4,893-row step table (tag, line, click, outcome, cue) **exactly**. It matched β_z, the
held-out gain, every per-date gain, the jackknife interval, the dominant-date refit and
both rotation p values to 8 decimals, and gave the same verdict. The only disagreement
was in the absorption diagnostic. The first scorer version also counted other rows that
entered only during abstained steps, and dropped 63 codas instead of 48. The plan defines an
entering row as a cue at a retained step, so we corrected the scorer to match the checker
(odds ratio 0.970 → 0.985). That diagnostic is not part of the verdict. The checker
lists 18 places where it had to interpret the plan in its docstring. None changes a frozen
number.

## What this does and does not show

- It is an independent check of [#42](https://github.com/DenisSergeevitch/whales2human/pull/42),
  using a different method on largely the same recordings. S19A re-annotates the S01
  dialogue tags, and only sw103a is new. #42 found that an entry did not forecast an early
  ending. Here, with the wearer's own previous length and current gaps in the baseline, an
  entry also did not forecast a later ending. Both results are consistent with the wearer
  finishing its coda as planned. Neither excludes small effects. Here the interval still
  allows a 29% drop or a 23% rise in the stop odds.
- **Strongest rival: annotation.** When two click trains overlap, an annotator may assign
  some of the other whale's clicks to the wearer's coda, or cut a long coda in two. Timing
  alone cannot separate this from behavior. The absorption check bounds only the first case.
- Other voices are local annotated roles, not identified whales. A click on the wearer's tag
  does not show that the wearer attended to it.
- The recordings have been used by many earlier tests. This is not a replication.

## Next decisive test

The test needs new tags, with the same frozen model and both directions reported. It also
needs codas whose overlapping clicks were checked from audio, so that click assignment
during the overlap does not depend on timing. More than one dominant tag is needed. Today
half of all entered clicks come from sw061b.
