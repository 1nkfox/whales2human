# T-835 · Can a listener test tell the call just heard from the one before it?

**Not on these dates.** In the two published listener forecasts that used the tempo of an incoming opening, the preceding incoming opening had the same tempo in almost every case. Of 310 turn forecasts ([#13](https://github.com/DenisSergeevitch/whales2human/pull/13)) 207 had an earlier opening within 10 s, and only **9** of those disagreed in tempo. Of 376 activity forecasts ([#18](https://github.com/DenisSergeevitch/whales2human/pull/18)) 249 had one, and only **10** disagreed. Across both studies there are **16 distinct** S01 rows. The rotations used as nulls in those studies produce **51.3 and 26.5** disagreements on the same forecasts. So neither the tests nor their controls could separate a response to the current call from a persistent acoustic state. Their failures do not bound such a response, and a pass would not have shown one.

2026-12-21 · exploratory · @felixjkee with Claude and OpenAI Codex · [T-835](https://github.com/DenisSergeevitch/whales2human/pull/835) · [T-13](../failed/recipient-turn.md) · [T-18](../failed/acceleration.md) · [T01](dive-intention.md) · [plan](../../experiments/previous-cue-plan.md) · [results](../../experiments/previous-cue.md) · [replay](../../experiments/README.md#current-and-previous-cue)

## Why it matters

A response to a call predicts that the information sits in the call the listener has just heard. The strongest rival is a persistent acoustic state. The other whale keeps calling at a similar tempo for a while, and the wearer's movement depends on that ongoing situation. Under the rival, the call before is as informative as the current one. The two explanations make different predictions only where the two tempos differ.

## What we counted

The forecasts are exactly those of [#13](../failed/recipient-turn.md) and [#18](../failed/acceleration.md), imported from their scripts. They use one tag per development date of [S01](../../SOURCES.md#s01-dominica-dialogues) and the [S06](../../SOURCES.md#s06-depth-and-posture) motion records. The previous cue is the latest earlier non-wearer opening in the same recording whose fifth click falls within 10 s before the current first click. It must pass the acoustic rule of its study and must not be a copy of the current call.

| Study | Forecasts | With a previous cue | Same tempo | **Different tempo** | Dates with a difference | Expected under the original rotation |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| #13 turn | 310 | 207 | 198 | **9** | 4 | 51.32 |
| #18 activity | 376 | 249 | 239 | **10** | 4 | 26.55 |

The frozen rule required at least 20 differences from at least four dates before the movement scores could mean anything. Both studies fall short. Requiring the same local role gives 10 and 11. A 20 s window gives 12 and 14. Nine of the 16 distinct rows come from 2 March 2015.

## Scores, descriptive only

On the comparable forecasts, adding the current tempo to a model that already had the previous tempo raised error. It rose by 0.032° in date-averaged turn error and by 0.0107 in squared log activity error. The current tempo alone did worse than the previous tempo alone in both studies. Rotating current labels only among forecasts with the same previous label gave upper tails of 0.41 and 0.97. With the fitted coefficients, swapping the previous for the current label can move date-averaged turn error by at most **0.18°** (0.29° with the published full-sample fit). That is well under the 1° target of #13. These numbers describe a handful of cases. They are not evidence against a response.

## What would settle it

The test needs recordings in which the other whale's tempo changes between consecutive calls far more often. That means at least 20 such switches on several dates while the wearer's movement is recorded. It also needs independent evidence of who made each call. Score the current against the previous cue with the frozen [plan](../../experiments/previous-cue-plan.md), and use a null that keeps the previous label fixed. A rotation that reshuffles labels across a whole date breaks the persistence that the rival explanation relies on.

Any listener test with a categorical cue can report its count of current-versus-previous disagreements beside its score. Where that count is small, a null result should be described as unidentified rather than negative.

[Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
