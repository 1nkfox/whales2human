# T-NEW · A buzz's own sound did not reliably mark the caller's last buzz of the dive

22 December 2026 · @aklto with Claude Code (Opus 5.5) · PR pending · [Frozen plan](../../experiments/last-buzz-plan.md) · [Replay](../../experiments/README.md#last-buzz-of-the-dive)

**Failed on the frozen rule. On ten 2024 tags, adding a buzz's duration and click rate to a dive-phase and movement forecast raised mean log loss from 0.741 to 0.780 nats per buzz (gain −0.038; tag bootstrap 95 % −0.147 to +0.023; 6 of 10 tags improved).** One tag decides that sign: U006 contributes a single buzz, the only one in its dive, and the sound model made that miss worse. Without that tag the gain is +0.014 (post hoc, below). That is not a held result. It is a rule that failed its test, and the post hoc numbers show by how little.

## Question

The caller stage asks whether a sound predicts what the same whale does next, on recordings not used to choose the rule. [W02](../../discoveries/dive.md) relates coda openings to dive length, but every Dominica date that has both caller-attributed codas and a depth record has already been spent. The plan lists the other collections we checked. None has codas together with the caller's depth. This study uses the closest available alternative. A **feeding buzz** is a biosonar sound produced by the tag wearer. Does its sound tell, at its end, whether it is the wearer's **last buzz of the dive**? In other words, does the whale make no further prey-capture attempt before the dive ends? A buzz is not a communicative coda, so this result does not move the progress bar.

## Data and split

[Zaffina et al. release 8ae26d8](../../SOURCES.md#s590z-dominica-feeding-buzzes), CC BY 4.0. Credit the Dominica Sperm Whale Project (2014–18 field records), Project CETI (2024 records), the field and annotation teams, and Zaffina et al. for processing and release.

| Set | Role | Buzzes used | Dives | Groups | Last buzzes |
| --- | --- | ---: | ---: | ---: | ---: |
| DSWP 2014–18 | chose and fitted the rule | 3,685 of 3,686 | 243 | 20 whales | 243 |
| CETI 2024 | held test | 231 of 336 | 19 | 10 tags | 19 |

In the 2024 file, 105 buzzes lack kinematic fields and were excluded; the plan counted these exclusions in advance. "Last" is defined on all listed buzzes of a dive before that exclusion. The two sets are different years and projects in the same population. The release has no identity crosswalk, so the same animals may appear in both. At best this test could pass **held**, not **transferred**.

## Forecast (frozen)

At the end of each buzz, give the probability that it is the last buzz listed in its dive. The baseline uses log buzz order, mean depth, depth relative to the deepest earlier buzz in that dive, and the vertical velocity and direction before the buzz. The sound model adds log duration and median click rate. Both are ridge logistic models (0.01 penalty) with each whale weighted equally, fitted once on DSWP and never refitted. The score is the mean log loss per tag. **Held** required a positive mean gain, a bootstrap lower bound above zero and at least 60 % of tags improved.

## Result

| Tag | Buzzes | Last | Base log loss | + sound | Gain |
| --- | ---: | ---: | ---: | ---: | ---: |
| U001 | 15 | 1 | 0.2081 | 0.2082 | −0.0001 |
| U004 | 26 | 2 | 0.1680 | 0.1401 | +0.0279 |
| U005 | 12 | 1 | 0.2207 | 0.2079 | +0.0128 |
| U006 | 1 | 1 | 5.0346 | 5.5470 | −0.5124 |
| U008 | 28 | 2 | 0.2998 | 0.3049 | −0.0051 |
| U009 | 10 | 1 | 0.2581 | 0.2059 | +0.0522 |
| U010 | 54 | 4 | 0.1821 | 0.1816 | +0.0005 |
| U011 | 67 | 5 | 0.1733 | 0.1771 | −0.0038 |
| U012 | 10 | 1 | 0.2601 | 0.2295 | +0.0306 |
| U013 | 8 | 1 | 0.6075 | 0.5934 | +0.0141 |
| **Mean (equal tags)** | 231 | 19 | **0.7412** | **0.7796** | **−0.0383** |

The mean Brier score improved slightly (0.1631 to 0.1606), but the planned score was log loss. **Verdict: failed.**

**The counterexample.** U006's only complete buzz is order 1 in dive V009, at 634 m, with near-zero vertical speed and the whale not yet rising. Its rate was fast (70.7 clicks/s). The baseline gave it a 0.65 % chance of being last. The sound model lowered that to 0.39 %, because on DSWP fast buzzes were less often last. That is U006's only buzz in the whole file. A truncated record would explain it more simply than a real one-buzz dive, and the release cannot tell the two apart. If the record was truncated, the "last" label is an artifact. Either way, the frozen tag-equal score gave this one buzz 10 % of the weight. Its gain of −0.512 outweighs the other nine tags combined. (Earlier wording: "A one-buzz dive is exactly the case a dive-phase forecast cannot anticipate. The sound made that miss worse." Corrected after review because it was unsupported.)

**Direction on 2024 dives (descriptive).** In 12 of 18 dives with at least three buzzes, the last buzz was longer than the median of the others (DSWP: 66 %). In 10 of 18 it was *faster* (DSWP: 32 %). In 2 of 18 it was deeper (DSWP: 12 %). The duration pattern went the same way and the rate pattern did not. With 18 dives, both are weak evidence. For example, 12 of 18 is compatible with no preference (two-sided binomial p ≈ 0.24).

## Post hoc sensitivities (after the verdict; not used for it)

- **Without single-buzz tags** (here only U006): gain +0.0143, bootstrap +0.0033 to +0.0269, 6 of 9 tags improved. These numbers would pass the frozen criteria, but this exclusion was chosen after seeing U006.
- **Event-weighted** log loss: 0.2383 against 0.2343, gain +0.0040.
- **One sound feature at a time** (DSWP-fitted): duration alone −0.0055 with all tags and +0.0108 without U006; rate alone −0.0347 and +0.0041.
- **Development check**, leave-one-whale-out on DSWP: gain +0.0028 (bootstrap +0.0010 to +0.0046), 16 of 20 whales improved. Even where the rule was chosen, the effect was small.

## Corrections after review (post hoc)

An independent review of the branch found no wrong numbers. It raised the following points, each handled here.

- **Excluded tags.** The 105 buzzes without kinematics are three whole tags: U002 (63 buzzes, 3 dives), U003 (19, 1) and U007 (23, 1). Together they hold 5 of the file's 24 dives and 5 last buzzes. The exclusion follows the frozen plan. It removes whole tags rather than selecting buzzes, so it cannot pick favourable rows within a tag. The test still has only 10 of 13 tags.
- **Dates and encounters.** The release gives no recording dates for either collection, and its 2024 file has no date column. We cannot name the dates in each split. We also cannot check whether two 2024 tags were on the same group on the same day. The tag bootstrap treats the ten tags as independent. Concurrent tags would make the interval too narrow. That would not change the failed verdict.
- **Recount scope.** `last_buzz_recount.py` deliberately reimplements the *same frozen specification*, with a different reader and solver. It is an implementation check, not an independent design. After review it also recounts the post hoc numbers that the text relies on: without U006, +0.014333 (CI +0.003277 to +0.026858), 6 of 9 tags improved; event-weighted, +0.004028. It also lists the excluded tags. It does not recount the development leave-one-whale-out figure or the single-feature sensitivities.
- **How informative.** The frozen metric let one buzz decide the verdict. On the other nine tags the gain is small. The verdict is formally *failed*, but the fairer reading is that these 2024 data barely inform the question either way.

## What this does and does not show

- The forecast addresses the caller's own next transition (no more prey capture in this dive), with dive phase and movement controlled at the moment of the buzz. It failed on the frozen rule. If any signal exists, it is small (about 0.003–0.014 nats per buzz) and fragile, and the click-rate half of the rule did not repeat in 2024.
- Prey type or capture success could drive both buzz length and the decision to stop. No listener is involved, and nothing here says another whale hears or uses a buzz.
- A dive's listed last buzz can be a non-final buzz if annotation was missed or the record ended. Missing annotation is not silence.
- Ten tags, 19 dives and 19 positive events give little power. Repeat animals between years cannot be excluded.

## Next test

Fix the rule as it stands now, including how single-buzz dives are handled, before seeing more data. Then test it on another independent buzz collection with kinematics, such as further CETI seasons or the Azores S744A tags. For the caller stage itself, a coda-based caller link needs a new collection with caller-attributed codas and the caller's depth.

## Related work

[T-590](../current/tempo-pause.md) used the same split for tempo and the pause before the next train. [T-571](final-buzz.md) tested another whale's lull against the last buzz minute. Open [#1144](https://github.com/DenisSergeevitch/whales2human/pull/1144), [#1114](https://github.com/DenisSergeevitch/whales2human/pull/1114), [#1110](https://github.com/DenisSergeevitch/whales2human/pull/1110), [#1038](https://github.com/DenisSergeevitch/whales2human/pull/1038) and [#1010](https://github.com/DenisSergeevitch/whales2human/pull/1010) each test a buzz against *another* whale's strokes, depth move or retreat. These are listener designs; this study looks at the caller's own next step (citations added after review). Open [#1111](https://github.com/DenisSergeevitch/whales2human/pull/1111) tests a caller's last coda against its next coda, not its behaviour. Open [#356](https://github.com/DenisSergeevitch/whales2human/pull/356) and [#224](https://github.com/DenisSergeevitch/whales2human/pull/224) weigh W02 against descent speed. None scores a buzz against the caller's own end of foraging.
