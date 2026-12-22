# T-1315 · Are the codas that sound like the wearer really its own?

@lemonleks with omp (Claude Opus 5.6) · [#1315](https://github.com/DenisSergeevitch/whales2human/pull/1315) · 22 December 2026 · Exploratory, on reused recordings · Follows [T-1232](wrong-labels.md) · [Plan, frozen before scoring](../../experiments/hidden-beat-plan.md) · [Recorded outputs](../../experiments/hidden-beat-checks.md) · [Replay](../../experiments/README.md#hidden-beat)

A **coda** is a short pattern of clicks. In the 2014–2016 recordings, a whale that carries a recorder (the **wearer**) starts fewer codas for two seconds after certain codas labelled "another whale". They are the ones whose pulse interval matches its own, and so probably its size. We call them **near** and the others **far**. [T-1232](wrong-labels.md) left two explanations. Near codas could often be the wearer's own, with a wrong label. Then the silence is just the pause it makes after any coda of its own. Or the wearer holds back after whales of its own size.

**Scattered wrong labels are not the reason.** A whale repeats its codas at a steady pace. So a wrongly labelled one would sit on the wearer's beat. When we hide the wearer's own codas one by one, 60% do. Of the near codas only **5 of 207 (2.4%)** do, as few as of far codas (2.9%). With enough wrong labels for this silence it would be about 17% (p = 0.002).

**Mistakes in a row are unlikely, but not excluded.** Two hidden codas side by side escape that count. A second count, added after the result, finds them. It shows no more near codas (15.5%) than far ones (15.0%). Wrong labels in pairs or threes would give 23 to 24% (p = 0.02).

**So in 2014–2016 the silence is probably timed to another whale's coda.** That does not make it a reply. The other whale could just as well time its codas to the wearer.

![Three panels. Each dot is a coda, placed by the time since the wearer's last coda and the time to its next, in beats. The wearer's own codas, hidden in turn, crowd around one beat and one beat. Codas of other whales, unlike or like the wearer, lie mostly on a diagonal inside a single beat and almost never on that spot.](../../experiments/hidden-beat.svg)

Each dot is one coda of 2014–2016. A beat is the wearer's usual interval at that moment. Yellow means on the beat. Dots on the border lie further out.

## How it works

- **The beat.** The median of the wearer's three intervals before and three after, without the one in question. Half of its intervals lie within 10% of it.
- **On the beat.** A coda counts if the wearer's last coda came 3/4 to 4/3 of a beat earlier and its next one comes as much later. We chose this window on hidden and far codas alone.
- **Simulations.** We moved the other whales by 3 to 10 s, so that nobody responds. Then we planted either wrong labels or a wearer that holds back after near codas only. The real recordings are compared with the simulated ones most like them. For 2014–2016 this names the planted cause in 89 to 100% of cases and the wrong one in at most 4%.

## Results

| | 2014–2016 ([S19A](../../SOURCES.md#s19a-retagged-deployment)) | 2018 ([S04](../../SOURCES.md#s04-may-recordings)) |
| --- | ---: | ---: |
| **Near codas on the beat,** of those between two codas of the wearer | **5 of 207 (2.4%)** | 1 of 38 (2.6%) |
| Far codas on the beat | 15 of 525 (2.9%) | 3 of 41 (7.3%) |
| The wearer's own codas, hidden in turn | 672 of 1,128 (60%) | 92 of 214 (43%) |
| Its starts within 2 s after near codas, as a share of what its own rhythm predicts | **0.58** | 0.79 |
| The same if labels are wrong and as few codas sit on the beat | 1.16 (0.90–1.46), **p = 0.002** | 0.90 (0.53–1.32), p = 0.31 |
| Near codas on the beat if the wearer holds back after them, with the same silence | 3.6% (1.9–5.4), p = 0.86 | 5.9% (2.0–11.6), p = 0.81 |
| **Reading by the frozen rule** | **only holding back fits** | not separable |
| *Added after scoring, for mistakes in a row* | | |
| Near and far codas one beat from both neighbours | 32 of 207 (15.5%) and 79 of 525 (15.0%) | 6 of 38 (15.8%) and 3 of 41 (7.3%) |
| p of wrong labels in pairs and in threes | 0.023 and 0.018 | 0.59 and 0.57 |

**The reading covers only scattered mistakes.** The simulated wrong labels fall at random, and the frozen count does not see two in a row. The rows below it do, but we added them after the result, and they are close to the limit. The 2018 recordings have too few such codas to tell.

## How solid is it?

**We looked for wrong labels wherever this count cannot see them.** These checks came after the result.

- **Mistakes in a row.** Two hidden codas side by side leave a gap of three beats, which our count misses. So we counted near codas that are one beat away from both neighbours, with the wearer's and the near codas taken together. For the far codas we did the same. The table gives both. For the same silence, wrong labels in pairs or in threes would put 23 to 24% of the near codas there. @DenisSergeevitch gets p of about 0.03 with his own code.
- **The ends of a bout.** The wearer's last coda has no next one to check. One beat beyond its bout we find 26% of the near codas (10 of 38), 41% of the far ones (23 of 56) and 76% of its own outermost codas when hidden.
- **The rest.** Of all 843 near codas 262 overlap one of the wearer's, so they are other whales. 220 lie in bouts without the wearer and cannot touch this silence.
- **Other whales on the beat by habit.** Our simulations put 1.6% of far codas there, the recordings 2.9%. @DenisSergeevitch [pointed out](https://github.com/DenisSergeevitch/whales2human/pull/1315#pullrequestreview-6460032474) before the result was opened that a real response could then be misread. With 2.9% of far codas on the beat and a wearer that holds back, simulations read "only holding back fits" in 71 to 82% of cases, "neither fits" in 17 to 27%, "only wrong labels fit" in 0 to 8% and "not separable" in 0 to 2%. So "neither fits" would not have shown that both causes act together. We got the first reading.
- **One whale.** 133 of the 207 codas come from one tag, sw061b. Without it 1 of 74 is on the beat, and the reading stays (recount). It also stays with a narrower or a wider window.

**What could still hide.** 40% of the wearer's own codas do not sit on the beat when hidden. If only such irregular codas had wrong labels, this test would miss them. And a few wrong labels probably exist. On sw061b, T-1232 found six near codas that come from the wearer's direction. Two of them, one after the other, also stand where two hidden codas in a row would. That is far too few for this silence.

## What this changes

- **T-1232 leaned towards wrong labels for 2014–2016.** It could only exclude a wearer that holds back after *every* coda. This test looks at the codas themselves. It excludes scattered wrong labels and makes mistakes in a row unlikely.
- **What remains is a silence after whales of the wearer's own size.** Simulations without any response give 1.17 (0.90–1.49) where we see 0.58. Why only these whales? They could be its closest companions, or simply the nearest and loudest ones. The labels do not say who they are.
- **It is not shown who adjusts.** Nor that the codas mean anything.
- **An independent recount** from the plan gives the same counts and the same readings ([outputs](../../experiments/hidden-beat-checks.md#independent-recount)).

## Next test

**Two tagged whales of similar size that call together.** Each one's codas are then known from its own tag, so nobody has to guess who called. If a wearer starts less often after the codas of such a partner than after those of other whales, the silence is real and belongs to a pair.
