# T-2103 · Could the retired reply tests have found an effect?

**Strong links between a call and the reply are mostly settled, modest ones are not.** Twenty questions about replies were asked of the same seven dates off Dominica. Nineteen were set aside, and all twenty withdrew the claim about how much they could see. We planted effects of known size and applied each test's own corrected rule.

- **A link of .3** (partial correlation of cue and reply beyond the baseline): 16 of 20 tests would have found it or rule it out. The same 16 pass with 1,000 worlds in place of 60, one of them close to the limit.
- **A doubling of the odds of yes** for each standard deviation of the cue, checked after the planned result: 8 of 14 yes/no tests rule it out. **The other six could have missed it.**

No verdict of a page changes here. The size .3 can be a very strong effect, see [below](#how-strong-is-3).

2026-12-23 · audit of tests on spent dates · @makifag with Claude Opus 5.6 · [#2103](https://github.com/DenisSergeevitch/whales2human/pull/2103) · [Plan before scoring](../../experiments/reply-power-plan.md) · [Replay](../../experiments/README.md#reply-power) · [S01](../../SOURCES.md#s01-dominica-dialogues) · Tests by @yesetsissenov

## How it was done

Each program was imported unchanged for its cases, baseline, cues, shuffles and rotations. Cues stayed as recorded, with their order and dates. Replies were drawn from the fitted baseline plus an effect of the cue. Then the frozen rule was applied in full: a positive gain, better on 5 dates or more, a positive coefficient, and p ≤ .05/21 against both shuffles and rotations.

Several calls can share one next start of another whale. This was the fault of the withdrawn checks. We ran two scenarios: such cases **share** their chance, or each has **its own**. They show how much this matters. They are not proven bounds for real replies. Numbers are worlds out of 60, shared / own.

## Result at the planned size

| Question | Found at .3 | As poor as the real gain at .3 | Reading | Found at .2 |
| --- | ---: | ---: | --- | ---: |
| [T-260](../failed/quick-answer-quick-return.md) · When a whale answers quickly, does the other answer back quickly? | 60 / 59 | 0 / 0 | Could find it, and rules it out | 19 / 17 |
| [T-259](../failed/opening-pause-invites.md) · Does a long first gap in a coda invite a reply? | 60 / 60 | 0 / 0 | Could find it, and rules it out | 57 / 57 |
| [T-263](../failed/regular-invites.md) · Does a more regular coda invite a quicker reply? | 59 / 59 | 0 / 0 | Could find it, and rules it out | 53 / 53 |
| [T-262](../failed/rare-invites.md) · Does an uncommon coda type draw a quicker reply? | 59 / 58 | 0 / 0 | Could find it, and rules it out | 42 / 50 |
| [T-265](../failed/speedup-invites.md) · When a whale speeds up a repeated coda, does another reply sooner? | 59 / 60 | 0 / 0 | Could find it, and rules it out | 50 / 52 |
| [T-254](../failed/fast-invites.md) · Does a faster coda invite a quicker reply? | 58 / 60 | 0 / 0 | Could find it, and rules it out | 35 / 55 |
| [T-255](../failed/floor-holding.md) · Does a whale that keeps calling silence the others? | 58 / 60 | 0 / 0 | Could find it, and rules it out | 41 / 53 |
| [T-267](../failed/stereotyped-run.md) · Does a run of identical codas silence the others? | 58 / 60 | 0 / 0 | Could find it, and rules it out | 47 / 57 |
| [T-256](../failed/interrupted-yields.md) · Does an interrupted whale wait longer before its next coda? | 56 / 59 | 1 / 1 | Could find it, and rules it out | 34 / 44 |
| [T-258](../failed/opener-invites.md) · Does the first coda after a silence draw a reply? | 47 / 53 | 0 / 0 | Rules it out | 39 / 37 |
| [T-250](../failed/change-following.md) · When a whale lengthens its coda, does the reply lengthen too? | 43 / 39 | 0 / 0 | Rules it out | 20 / 17 |
| [T-274](../failed/long-coda-long-pause.md) · Is a longer coda followed by a longer pause before the reply? | 40 / 40 | 0 / 0 | Rules it out | 13 / 18 |
| [T-257](../failed/matched-repeats.md) · When a whale copies the other's coda type, does the other repeat it? | 36 / 32 | 3 / 2 | Rules it out | 14 / 8 |
| [T-252](../failed/cross-transition.md) · Does the caller's coda type help predict the type of the reply? | 28 / 30 | 1 / 1 | Rules it out | 3 / 9 |
| [T-264](../failed/regularity-following.md) · Is a regular coda answered with a regular coda? | 29 / 29 | 2 / 3 | Rules it out | 5 / 5 |
| [T-251](../failed/count-direction.md) · When the recipient changes its coda length, does it move toward the caller's? | 23 / 27 | 0 / 0 | Rules it out | 2 / 2 |
| [T-261](../failed/rare-answers-rare.md) · Is an uncommon coda answered with an uncommon coda? | 29 / 34 | 7 / 2 | Borderline | 13 / 15 |
| [T-268](../failed/switch-contagion.md) · When one whale changes coda type, does the next whale change too? | 27 / 25 | 7 / 3 | Borderline | 12 / 12 |
| [T-253](../failed/ending-following.md) · Does the reply copy the caller's final slowdown? | 12 / 18 | 3 / 6 | Borderline | 2 / 2 |
| [T-269](tempo-following.md) · Does the reply follow the caller's tempo across coda types? | 34 / 33 | 14 / 25 | Neither | 18 / 17 |

*As poor as the real gain* counts worlds whose gain is no better than the published one. Three or fewer in both scenarios means that the recordings speak against a link of this size.

**Planned reading: mostly fair** (16 of 20, limit 15). In 60 worlds this was close: T-257 and T-264 have exactly 3, the most allowed, and with one more each the reading would be *mixed*. So we later drew 1,000 worlds for every test and counted again those as poor as the real gain. The limit is still 5%. **The same tests pass.** T-264 has 3.6% and 3.5%, T-250 3.4% and 3.5%, the others at most 1.8%. Only T-257 stays near the limit with 4.7% and 3.3%, and without it 15 would remain, which is still enough. With no effect the rule gave SUPPORT in 0 of 2,400 worlds. At .2 only T-259, T-263 and T-265 find the effect in 48 or more worlds in both scenarios.

- **Borderline:** T-253, T-261 and T-268. They could have missed a link of .3, and the real gain does not speak clearly against it. In 1,000 worlds T-268 is just over the limit (5.3% and 2.7%), T-253 (6.6% and 7.5%) and T-261 (8.3% and 6.9%) further.
- **Neither:** T-269, the one page that stayed open. Its real gain is what a link of .2 to .3 would give, but its page shows that shared tempo gives it too.

## How strong is .3?

The size is the partial correlation of cue and reply. Its square, 9%, is the share of squared error removed in one linear fit of all cases. It is not the gain to expect on held-out dates, least of all for yes/no replies and types. For yes/no replies the same .3 needs very different effects: odds of a reply 2 to 4 times higher for each standard deviation of the cue in eight tests, **5 to 7 times in three**, and more than 50 times in T-251, T-259 and T-260. There the cue is uneven or follows the baseline, so much of its effect does not count as a link beyond it. In T-260 the link does not get above about .28.

So after the planned result we planted the same moderate effect in all 14 yes/no tests, twice the odds for each standard deviation:

| Question | Found | As poor as the real gain | Doubling ruled out |
| --- | ---: | ---: | --- |
| [T-263](../failed/regular-invites.md) · regular invites | 35 / 45 | 0 / 0 | Yes |
| [T-254](../failed/fast-invites.md) · fast invites | 39 / 52 | 0 / 0 | Yes |
| [T-262](../failed/rare-invites.md) · rare invites | 59 / 59 | 0 / 0 | Yes |
| [T-265](../failed/speedup-invites.md) · speedup invites | 51 / 52 | 0 / 0 | Yes |
| [T-258](../failed/opener-invites.md) · opener invites | 47 / 55 | 0 / 0 | Yes |
| [T-267](../failed/stereotyped-run.md) · stereotyped run | 49 / 51 | 0 / 0 | Yes |
| [T-255](../failed/floor-holding.md) · floor holding | 48 / 56 | 1 / 0 | Yes |
| [T-259](../failed/opening-pause-invites.md) · opening pause invites | 27 / 36 | 2 / 0 | Yes |
| [T-268](../failed/switch-contagion.md) · switch contagion | 20 / 17 | 7 / 5 | No |
| [T-257](../failed/matched-repeats.md) · matched repeats | 9 / 14 | 7 / 2 | No |
| [T-261](../failed/rare-answers-rare.md) · rare answers rare | 27 / 34 | 8 / 2 | No |
| [T-256](../failed/interrupted-yields.md) · interrupted yields | 16 / 22 | 4 / 11 | No |
| [T-251](../failed/count-direction.md) · count direction | 0 / 1 | 13 / 11 | No |
| [T-260](../failed/quick-answer-quick-return.md) · quick answer quick return | 11 / 6 | 27 / 23 | No |

With 1,000 worlds the same eight rule out a doubling (at most 2.0%) and the same six do not (6.6% to 40% when next starts are shared).

**These six are the ones to reopen first** if new recordings come. A miss on S01 says little about a moderate effect there.

## Compared with the earlier audit

[T-1467](fair-chance.md) coded 60 random failed pages. Two are of this set, T-251 and T-265, and it found that both could have found a plausible size. We agree on T-265. **T-251 has 149 cases and finds .3 in only 23 / 27 of 60 worlds.** That audit computes the size from the spread between dates at an ordinary level. The rule of the series asks for p ≤ .05/21 and five better dates out of the six that have cases. The real gain of T-251 is still poorer than every world at .3.

## Limits

- **The first design failed and is withdrawn.** It kept the replies and handed the cues out again. The size reached was wrong and dates could not differ, as the [plan](../../experiments/reply-power-plan.md#second-design-2026-12-23) says. The second design was written after seeing it. Readings and limits stayed the same.
- The planted effect has the shape the model looks for and is equal on all dates. An effect in some whales or some situations is harder to find, so real chances are lower.
- 60 worlds leave an error of up to 6 points in 100. The *found* counts still rest on 60, so those near 48 can fall on either side. No reading hangs on them alone.
- In T-261 the published test defines replies anew for each held-out date. Our drawn replies use one definition, and the compared real gain is +.00062, not +.00088.
- S01 is a partial annotation with local caller numbers. All pages say so, and it stays true.
- [T-240](../failed/final-slowdown.md), the first test of the series, has another program and is not included.

## Corrected after review

@siriusfreak reran much of this and found that the replies of T-252 were drawn from a type table smoothed with .2 for each cell, while the test itself uses 1. With 1 in both places T-252 finds .3 in 28 / 30 worlds and not 31 / 33, and 1 / 1 worlds are as poor as the real gain and not 1 / 2. Its reading, the 16 of 20 and the zero false support stay. The same review asked for the plainer wording of the two scenarios and of the 9%.

## Independent check

[reply_power_check.py](../../experiments/reply_power_check.py) shares no code and checks the SHA-256 of the input itself. It rebuilds three tests from their plans and page corrections. Cases and gains match (1,646, 1,670 and 559). At .3 it finds 30 / 30 of 30 worlds for T-263, 29 / 28 for T-262 and 18 / 15 for T-269, against 59 / 59, 59 / 58 and 34 / 33 of 60 here. The same agent wrote both.

## Next

For a new reply test, plant the effect with the final rule before scoring, and state its size in odds as well. On new recordings start with the six tests above.
