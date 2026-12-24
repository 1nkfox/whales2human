# T-2627 · On the tags of 2014 to 2016 sperm whales start calls like animals that call together, not like animals that take turns

**We ran our own timing measures on six sets of callers whose way of calling is known. Laughing people and bushcrickets, which call together, came out as "together". None of the three sets of turn takers did. The published whale numbers fall on the side of the laughing people.**

**One whale number fits nobody.** After another whale's call ends, a tagged whale starts *fewer* calls for two seconds (0.78 of the usual). That can be read as holding back to let the other finish. In all three sets of turn takers starts are *more* common just then (1.26 to 1.56). So this pause is no sign of taking turns.

**This compares timing only.** It does not say why whales start together, and the near starts have not been confirmed outside these tags.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2627](https://github.com/DenisSergeevitch/whales2human/pull/2627) · 24 December 2026 · check of our own measures, follows [T-737](wearer-join.md), [T-2357](../failed/answering-alone.md) and [T-1402](pause-summary.md) · [plan, public before the score](../../experiments/known-callers/plan.md) (`6deb2d7d9`) · [output](../../experiments/known-callers/output.txt) · [checks after the score](../../experiments/known-callers/posthoc.txt)

## Why

A tagged sperm whale starts a *coda*, a short pattern of clicks, about 2.5 times as often in the second after another whale starts one. That is the most used result here about two whales. Is it an exchange, or a chorus? The same measures had never been tried on animals where we know.

All times of a set were multiplied by one number, so that its median call lasts as long as a median coda (1.008 s). The programs were not changed.

## Result

**1 means that the animals ignore each other.** Brackets give the 95% range from redrawing the groups.

| | Groups | Starts in the second after another's start | Starts within 0.15 s of another's | Starts in the 2 s after another's end | Name by the planned rule |
| --- | ---: | ---: | ---: | ---: | --- |
| **Known to take turns** | | | | | |
| Marmoset monkeys, apart | 16 pairs | **0.20** (0.13–0.35) | 0.78 (0.48–1.15) | 1.26 (1.00–1.61) | in turn |
| Marmosets in one cage | 10 pairs | **0.42** (0.23–0.62) | 0.72 (0.00–0.98) | 1.42 (1.04–2.01) | in turn |
| People talking | 35 groups | **0.85** (0.77–0.94) | 1.30 (1.16–1.44) | 1.56 (1.44–1.70) | no sign |
| **Known to call together** | | | | | |
| The same people laughing | 35 groups | **2.53** (2.06–3.07) | **2.47** (1.85–2.98) | 1.28 (1.07–1.55) | **together** |
| Bushcrickets | 13 choruses | **3.33** (2.58–4.20) | **8.85** (6.87–10.50) | 7.53 (1.00–11.02) | **together** |
| **Sperm whales 2014–2016**, published | 14 dates | **2.54** (2.06–3.13) | **2.40** (2.04–3.52) | **0.78** (0.63–0.96) | **together** |

The whale range for starts within 0.15 s comes from redrawing T-2357's published counts by date. No whale was scored again.

**Planned verdict: yes, the measures tell the kinds apart.** Both choruses were named *together*, two of three sets of turn takers *in turn*, none the wrong way round, and 8 of 200 runs with strangers (4%, limit 5%) got a name.

**Planned verdict on the pause: not a sign of taking turns.** We had said it would fall if starts were more common after an end in any set of turn takers. They are in people and in caged marmosets, and marmosets apart sit at the edge (1.00). One caution: made-up whales with shared busy minutes and no other link reach 1.25, so part of this rise may be busy minutes. A pause it is not.

**Where our predictions missed.** People talking were expected to have *fewer* near starts than chance and have more (1.30). Bushcrickets were expected to have a pause and have none.

**Frogs that call between each other** (four trios, shown only, they do not vote) come out *in turn* when pooled, and one by one they differ. The name does not mean a conversation.

## How far the likeness goes

- **Two of the whales' numbers are almost those of laughter:** 2.54 beside 2.53, and 2.40 beside 2.47. No set of turn takers comes near either.
- **A third is weaker.** Another's start 0.15 to 1 s before one's own: whales 1.34 (1.12–1.54), laughter 1.93 (1.60–2.23), people talking 1.12 (1.05–1.18).
- **The pause is unlike laughter too.** No set of the six has a pause.
- **Laughing "together" includes setting each other off.** In such recordings people join a laugh [about half a second](https://isca-archive.org/interspeech_2012/truong12b_interspeech.pdf) after it starts. So the name does not rule out that whales react to each other's codas. It rules against waiting for one's turn.

## Trying to break it

**Planned:** another scale for time.

| Name when | Marmosets apart | One cage | Talking | Laughing | Bushcrickets |
| --- | --- | --- | --- | --- | --- |
| all times halved | in turn | no sign | no sign | together | no sign |
| all times doubled | in turn | in turn | no sign | quick answers | too few |
| matched by the gap between calls | in turn | no sign | no sign | together | no sign |

The names come and go with the scale, but no set ever changes sides. In every version starts after another's start stay above 1 for both choruses, and never go clearly above 1 for turn takers.

**Chosen after the score:**

- **Strangers show a fault.** The plan ran 40 pairings with strangers per set. We raised that to 100 for the two sets that got names there. Animals that call rarely then look as if they take turns: caged marmosets in 9 runs, laughing people in 17. T-737's model ends a silence when everybody has been quiet for 30 s, so a long silence is only seen while others call. **This weakens the name *in turn* for the caged marmosets** (0.42, strangers 0.29 to 1.15), and with it our *yes*, which needed two such names. With so many pairings the 5% limit would not have been met. Marmosets apart are safe (0.20, strangers 0.84 to 1.40). **It works against *together*:** no run with strangers got that name, here or in the plan, and laughter reaches 2.53 where strangers have 0.30 to 0.89.
- **Missed calls.** With 30% of the others' calls removed both choruses keep their name in all runs, with 60% in 35 of 40. No turn taker becomes *together*.
- **Wrong callers.** With 10% or 25% of calls given to the wrong animal, again no turn taker becomes *together*. But the pause can appear from nothing: marmosets apart fall from 1.26 to 0.85 and 0.61, bushcrickets from 7.53 to 0.19. [T-1232](wrong-labels.md) already asked whether wrong labels make the whales' pause.
- **The animal with the second most calls instead of the most:** the same five names.
- **As few calls as the whales had.** Marmosets apart and bushcrickets keep their names in 20 of 20 runs. Laughter is too rare and keeps it in 3 of 20, though its numbers stay (2.50 and 2.01).
- **A second program** with its own readers counts near starts of 2.42, 1.31 and 0.78 for laughing, talking and marmosets apart (above: 2.47, 1.30, 0.78) ([output](../../experiments/known-callers/check.txt)). The same agent wrote both.

## Limits

- **2014 to 2016 only.** T-2357 did not find the near starts again in May 2018, in the recordings of 2022–23 or at the birth of 2023. For those years this page says nothing.
- **A weak pull can go unnamed.** Made-up whales that start together after 1 call in 10 were named in 59 of 100 worlds, after 2 in 10 in 94. None was named *in turn*.
- The kinds were known beforehand, partly from these same recordings. This is a test of the measures, not of the animals.
- Only two kinds of chorus, and one is people. The bushcricket tables hold only stretches in which all four males sang.
- 4,556 laughs without a length or time are left out.
- The measures look nearly the same forwards and backwards in time in every set. They cannot say who reacts to whom.

## What follows

- **Do not read the pause as good manners.** Turn takers do the opposite in these measures.
- **Do not call the 2.5 a reply rate.** In the same rooms people reach it when they laugh, not when they talk.
- **Next:** what sets whales off together? In laughter it is often a joke that all hear. A test needs a cue outside the codas, on tags whose callers are sure.

## Credit

Marmosets apart: Grijseels, Fairbank and Miller 2024, [paper](https://doi.org/10.1098/rspb.2024.0150), [data](https://doi.org/10.5061/dryad.9ghx3ffpx), CC0. Marmosets in one cage: Landman et al. 2020, [paper](https://doi.org/10.1371/journal.pone.0227392), [data](https://doi.org/10.17605/OSF.IO/PSWQD), MIT. People: Carletta et al. 2005, [AMI Meeting Corpus](../../SOURCES.md#sami-human-meetings), CC BY 4.0. Laughter overlap: Truong and Trouvain 2012. Bushcrickets: Hartbauer, Haitzinger, Kainz and Römer 2014, [Competition and cooperation in a synchronous bushcricket chorus](https://doi.org/10.5061/dryad.q824f), CC0. Tree frogs: Ota, Aihara and Aoyagi 2020, [Interaction mechanisms quantified from dynamical features of frog choruses](https://doi.org/10.1098/rsos.191693), [data](https://doi.org/10.6084/m9.figshare.c.4886823), CC BY 4.0. Whale measures: @Takexito ([#737](https://github.com/DenisSergeevitch/whales2human/pull/737), [#465](https://github.com/DenisSergeevitch/whales2human/pull/465)) and T-2357, on recordings of the Dominica Sperm Whale Project.
