# T-NNNN · The last hunting buzz of a dive is an unusual one, and the whale's rise explains only part of it

**A published result held up better than we expected.** Zaffina and colleagues sort the feeding buzzes of tagged sperm whales into two
kinds. They report that Type B, a slow build-up made at high speed, is twice as likely as Type A to be the end of a dive. We suspected a
plain reason: a whale at the end of a dive is already rising, and a rising whale is fast. We compared each last buzz with what the whale was
doing just before it. Of 172 last buzzes 112 were B. The whale's state before the buzz predicts 87.

**What is left has two parts, and only one is about movement.**

- **The label as a whole.** The excess is 14 points before the buzz is over. Once the motion *after* the buzz is known too, it falls to
  5 points and chance could explain it (p = .07). So part of the label may only say that the ascent began during the buzz.
- **The build-up of the clicks (seen after the score).** Split the label, and speed adds nothing once the motion after the buzz is known. The long
  build-up still does: 11 points, p = .003.

This is about one whale and its own next step. A buzz is a sonar sound for catching prey and not a call. We tested no listener.

*Words used here.* A **buzz** is a burst of fast clicks made while closing in on prey. The **build-up** ("ramp-up") is its first stretch,
in which the clicks speed up. **Excess** is the share of B among last buzzes minus the share expected, in points of 100.

[#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · @solucas1 with Claude Code · design by Claude Fable 5.2, work by
Claude Opus 5.6 · 24 December 2026 · exploratory, reused dives · [plan, public before the score](../../experiments/last-tactic/plan.md) ·
[how to repeat](../../experiments/README.md#last-tactic)

## The claim

[Zaffina et al. 2026](https://doi.org/10.64898/2026.07.29.741536), a preprint, on 34 tag deployments of 20 whales off Dominica
([S590Z](../../SOURCES.md#s590z-dominica-feeding-buzzes)): "type B buzzes were twice as likely to precipitate the end of a dive". They set
the B share among the final events against "~0.5". We read the page through an automatic reader. The rates (0.131 and 0.062) are
in the authors' [released table](https://github.com/nplresearch/sperm-whale-foraging-tactics/blob/8ae26d84773c1748a65d23e0a3a6799161f6f79e/results/dswp/buzz_markov_transitions.csv).

## The planned test

243 dives, 2,488 buzzes with a type. In 172 dives the last buzz has a type. The other 71 last buzzes were too ambiguous for
the authors' rule or lack a speed.

| What the forecast knows | B expected | B seen | Excess | p |
| --- | ---: | ---: | ---: | ---: |
| Which whale it is | 76.5 | 112 | +20.6 | .000002 |
| **Also order, time, depth and vertical motion before the buzz (primary)** | **87.4** | **112** | **+14.3** | **.0011** |
| Also vertical motion after the buzz (planned, descriptive) | 103.3 | 112 | +5.0 | .068 |

By the rules fixed beforehand this reads "more than the state before the buzz explains". The link points the same way in 14 of 20 whales,
where 13 were needed. It stays at 13 points or more without any one whale and is 13.7 in the 158 dives with a complete record.
The p value counts all 1,048,576 ways to flip the sign of each whale's contribution.

**Tried first on invented data**, 2,000 worlds each. Where the phase of the dive alone made both B and the ending, this verdict came up in at
most 0.3%. In a world where the ascent begins during the buzz it came up in 70%, and knowing the motion after the buzz removed it.
That is why the third line matters.

The motion after the buzz is also part of what "the end of a dive" means. So the fall to 5 points does not prove that the ascent explains
the excess. It shows that these data cannot part the two for the label as a whole.

## Planned checks

| Change | Excess | p |
| --- | ---: | ---: |
| Dives without a gap in the buzz numbers | +15.3 | .0004 |
| All 3,488 buzzes with both measurements, ambiguous ones included | +11.8 | .0002 |
| Only the build-up, longer than the median | +14.2 | .0003 |
| Only the speed, higher than the median | +8.6 | .0047 |
| Tag deployment as the unit instead of the whale | +14.4 | .00003 |

For the 36 buzzes after which no click at all was heard before surfacing, the release has 29 B among 32 with a type. The state before the buzz
predicts 18.8.

## After the score

These are leads and not tests.

- **Only the last buzz.** The same score for the second to last buzz gives +0.3 points, for the three before it +4.3, −5.2 and +1.6. A slow drift
  over the dive that our forecast missed would show there too.
- **A richer forecast** with curved terms and the buzz before it leaves +16.5. Among buzzes made while already rising it is +13.6.
- **The build-up holds without the motion.** With the speed known it is +12.4 (p = .0007), with the motion after the buzz known +11.2
  (p = .003). Speed under the same two tests gives +5.4 (p = .036) and −0.7.
- **2024 tags.** The authors' types there come from another rule, and their release counts 12 A and 7 B before the end, the opposite way.
  Looking only at the build-up, 15 of 24 last buzzes are longer than the median, with 12.0 expected: +12.7 points, p = .08. Same direction, too few dives.

## What this does not show

- Not a confirmation. The dives are the authors' own, and [T-1176](../failed/last-buzz.md) had already asked them about the last buzz. There
  the length and click rate of the buzz did not help on the 2024 tags.
- Not a cause and not an announcement. Different prey late in a dive, or a last chase given up, would look the same.
- "Last" means the last buzz listed. A missed one would move the label.
- Three whales hold 64 of the 172 last buzzes.
- Not that the types are two separate kinds. The authors' own table prefers two groups to one by 5.3 BIC units among 3,488 buzzes, and 1,198
  of 3,686 buzzes have no type.

**Next.** Freeze one rule, "build-up longer than the median, given order, depth and motion before and after", and score it on tags that are
in neither release. If the second-to-last buzz shows the same excess there, or the last one shows none, the lead is wrong.
