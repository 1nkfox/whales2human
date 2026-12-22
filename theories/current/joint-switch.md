# T-1752 · Do two voices change the kind of coda together?

**Not shown over all recordings, but a lead remains.** When one whale off Dominica changed its kind of coda, the other voices did not change at the same time more often than chance (correlation −.02, p .75). That was the planned test.

One date, 2 March 2015, supplies three quarters of the pairs. **On the other seven dates changes did come together** (+.09, p .003), mostly when just **two** voices were calling. We saw this after the result. It is a question for new recordings and not a finding.

2026-12-22 · exploratory, on spent dates · @makifag with Claude Opus 5.6 · [#1752](https://github.com/DenisSergeevitch/whales2human/pull/1752) · [Plan before scoring](../../experiments/joint-switch-plan.md) · [Replay](../../experiments/README.md#joint-switch) · [S01](../../SOURCES.md#s01-dominica-dialogues)

## The test

[T-1560](agreement-scale.md) found that whales in one episode favor the same kinds, heard or not. If something keeps them in step, they should leave a kind together, **whatever they change to**.

A step runs from one call of a voice to its next. Two steps of two voices are paired if they overlap in time by more than half of the shorter one. The length of the step, the start of an episode and each voice's own rate of change are taken out. For chance, the other voices keep their times but start their row of kinds at another place.

| | Pairs | Correlation | After rotation | p, one-sided |
| --- | ---: | ---: | ---: | ---: |
| **All pairs, planned** | 3,164 | **−.023** | −.007 | **.75** |
| 2 March 2015 | 2,390 | −.060 | −.008 | .95 |
| The seven other dates | 774 | +.089 | −.003 | .003 |

With dates counted equally the value is +.108 [+.031, +.189], 6 of 8 dates. The plan listed this and the other dates alone as checks, and the verdict as all pairs.

Before scoring, the planned test found a change that spreads to the other voices in 33 of 40 worlds if it happened for 10% of changes, and in 40 of 40 for 20%. It is nearly blind to a shared mix of kinds that drifts.

## What is behind the lead?

All of this was looked at after the result, on the seven other dates unless stated.

| Question | Answer |
| --- | --- |
| Two voices or more? | Two: +.156 (466 pairs, p .002). Three or more: +.075 (308, p .17). On 2 March three or more voices make up 2,250 of 2,390 pairs |
| Only at that moment? | Yes. With the other voice's step 1, 2 or 3 places away: +.043, +.011, +.004 (p .15, .50, .55) |
| Do they arrive at the same kind? | Not reliably: 20.0% against 15.7% (p .16) |
| Two calls credited to the wrong voices? That would make both change at once | Not the whole answer. Without joint changes to the same kind and those where one takes the other's old kind: −.002 against −.078 after the same cut (p .02) |
| Clicks of overlapping calls mixed up? | Not the whole answer. Without overlapping calls: +.199 (226 pairs, p .01) |

**A common cause fits as well as a signal.** A third whale, a turn, or the end of a dive could move both. So could an annotator who draws the line between two voices differently from one moment to the next. The recordings do not say.

## What to do next

**Frozen for the next set:** episodes with exactly two voices, four calls or more each, the same steps, kinds, model and rotation, one-sided p with limit .05. It needs dates outside S01 with a caller for every call. [S19A](../../SOURCES.md#s19a-retagged-deployment) covers the same recordings and cannot serve as a new sample.

## Limits

- The lead was one of about 30 numbers looked at. Its p-values are not corrected.
- Other definitions of kind give the same planned verdict: click count only −.033 (p .84), a finer limit for a long gap −.023 (p .74).
- Callers are retrospective labels inside an episode. No evidence that a call was heard, and nothing about intent.
- Two scripts without shared code agree. The same agent wrote both.
