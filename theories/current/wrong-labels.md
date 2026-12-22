# T-1232 · Do wrong labels explain the silence after another whale's coda?

@lemonleks with omp (Claude Opus 5.6) · [#1232](https://github.com/DenisSergeevitch/whales2human/pull/1232) · 22 December 2026 · Exploratory, on reused recordings · Follows [T-465](own-cycle.md), [T-516](may-own-cycle.md), [T-929](catch-up.md) and [T-1132](own-cycle-recount.md) · [Plan, frozen before scoring](../../experiments/miscredit-plan.md) · [Recorded outputs](../../experiments/miscredit-checks.md) · [Replay](../../experiments/README.md#wrong-labels)

**In the 2014–2016 recordings, quite possibly.** After another whale's coda, whales with a tag start fewer codas for two seconds. There, this silence follows mostly codas whose pulse interval matches the wearer's own. A whale that holds back after every coda would not do that (p = 0.004). Wrong labels would. If about one in ten codas labelled "another whale" were really the wearer's own, nothing else would be needed.

**In the 2018 recordings it stays open.** There the silence also follows codas that do not match, and ordinary wrong labels do not explain that (p = 0.009). But this rests on the pulse intervals in the worksheets. With intervals measured from the audio, too few codas are left to tell.

**So do not pool the two sets as one effect,** as [#901](../failed/who-adjusts.md) and our own [T-929](catch-up.md) did.

![Two panels, 2014–2016 and 2018. Black marks show how often the wearer starts after near and far codas. Bars show what simulations give. In 2014–2016 the mark after near codas lies left of the holding-back bar, and the mark after far codas lies inside the wrong-label bar. In 2018 it is the other way round.](../../experiments/miscredit.svg)

Black marks are the recordings. Bars hold 90% of the simulated ones. A coloured bar is what an explanation predicts for this kind of coda, once it matches the silence after the other kind.

## Why this question

A whale pauses after its own coda. So every coda of the wearer that is labelled "another whale" fakes a silence after another whale. T-465 already called its own result not robust, and every page on this silence left wrong labels open. None said how many mistakes it would take, or what the measure gives if no whale responds.

Labels can be wrong. [T-748](caller-audio.md) found that they follow loudness: a quiet coda of the wearer would count as another whale's. But nine in ten of the wearer's own codas share its usual pulse interval, to 0.10 ms. So wrong labels should sit among codas that are **near** the wearer's interval, and hardly ever among **far** ones.

We kept every coda of the wearer in place, moved the other whales by 3 to 10 s so that nobody responds, and planted either wrong labels or a whale that holds back. The test compares the real recordings with the simulated ones that resemble them. On the 2014–2016 set it names the planted cause in 85 to 98% of cases and the wrong one in at most 3%. On the small 2018 set it names the right one in only 17 to 69%.

## Results

| | 2014–2016 ([S19A](../../SOURCES.md#s19a-retagged-deployment)) | 2018 ([S04](../../SOURCES.md#s04-may-recordings)) |
| --- | ---: | ---: |
| Silences of the wearer, and starts that end them | 1,002 and 959 | 244 and 234 |
| **Starts within 2 s after near codas,** relative to the wearer's own rhythm | **0.58** | **0.79** |
| **After far codas** | **0.93** | **0.64** |
| Do wrong labels fit? They would give after far codas | 0.91 (0.76–1.10), p = 0.56 | 1.14 (0.82–1.61), **p = 0.009** |
| Does holding back after every coda fit? It would give after near codas | 0.99 (0.74–1.29), **p = 0.004** | 0.53 (0.30–0.87), p = 0.91 |
| **Frozen reading** | **only wrong labels fit** | **only holding back fits** |

The two sets give opposite readings, so by the plan we draw no joint conclusion.

- **"Only wrong labels fit" does not prove wrong labels.** A whale that holds back only after whales of its own size would leave the same trace. And a weaker response can hide behind it. With 10% wrong labels and a whale that skips a fifth of its starts, simulations give this reading in half of the cases. If it skips 30%, "neither fits" comes out in 54 to 60%. So that reading would have meant both.
- **The reference is not 1.** If nobody responds and all labels are right, the measure gives 1.14 in 2014–2016 and 1.13 in 2018. Whales call more in the same minutes. Earlier pages, ours included, compared with 1, so "0.95 without near codas" was read as no silence at all.

## Are there that many wrong labels?

| | 2014–2016 | 2018 |
| --- | ---: | ---: |
| Wrong labels at which half of the simulated recordings reach the published silence | 9–12% | 27% or more |
| At which one in twenty does | 5% | 10% |
| Most that overlapping codas allow (97.5%) | 9.7% | 24.5% |

**We cannot exclude it.** Two codas of the wearer never overlap, so wrong labels would lower the overlap of near codas. Near codas overlap the wearer slightly more than far ones do. That points to no wrong labels at all, but the limits leave room for enough of them (frozen reading, both sets). This assumes that near and far companions overlap the wearer equally often.

**A first direct look is undecided.** One tag of 2015 (sw061b) has public stereo audio for 218 codas, which gives every coda a direction ([T-914](stereo-caller-label.md)). It holds 43 near codas. 28 of them overlap the wearer, so they are other whales. 11 could be the wearer's own, and **6 of these come from the wearer's direction.** Far codas do so in 4 of 31 cases. That makes about 5 wrong labels among the 43, with limits from 2 to 7. With 5.4, one in twenty simulated recordings reaches the published silence, with 12 half of them. Afterwards we saw that the six form only two runs, so the limits are too narrow. And they are 4 to 29 dB quieter than the wearer's codas around them. They may be its own quiet codas or one companion right beside it.

## How solid is 2018?

**Not solid.** Three checks weaken "only holding back fits":

- **It assumes that wrong labels look like the wearer.** If a quarter of them had a strange pulse interval, wrong labels would still be rejected (p = 0.018). If half had one, no longer (p = 0.08). Then simulations with 10 or 20% wrong labels give "only holding back fits" falsely in 11 to 41% of cases.
- **It depends on 0.10 ms.** With 0.30 ms the reading is "not separable" (p = 0.057). The reading for 2014–2016 stays the same (p = 0.007).
- **It depends on who measured the intervals.** By the worksheets 142 of 241 codas are far. Measured from the audio ([T-1059](../failed/audio-caller-check.md)), only 45 are. Then both explanations fit (p = 0.39 and 0.44), and the test could hardly tell them apart anyway.

Remote recordings of 2022–23 also show a silence after far codas ([T-1056](remote-shortage.md)). That result is fragile too.

## What this does and does not show

- **It does not show that whales ignore each other.** Joining is untouched: wrong labels lower it, they cannot fake it. Both sets show it strongly (2.5 and 2.0 times as many starts within a second after another coda begins).
- **It does not show who adjusts.** Another whale that times its codas to the wearer's rhythm would look the same as a wearer that holds back.
- **Mistakes are random in our simulations.** Real ones may cluster. In runs of three it takes more of them (19% instead of 12% in 2014–2016).
- **The opposite mistake,** another whale's coda credited to the wearer, was not simulated.
- **An independent recount** from the plan gives the same hazard ratios and the same readings ([outputs](../../experiments/miscredit-checks.md#independent-recount)).

## Next step

**Check who made the near codas of 2014–2016.** To reach the published silence in even one of twenty simulated recordings, one in eight near codas must be the wearer's. So if none of 23 randomly chosen ones is, wrong labels are out (95%). This needs the full tag audio, and a cue other than loudness: the direction from the tag's two hydrophones, or a second tag.
