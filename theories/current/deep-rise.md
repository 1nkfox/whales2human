# T-PRNUM · Does another whale's coda make a deep listener start to rise?

**Evidence gap.** In the S01 annotations, every moment when a tag wearer was at least 50 m deep, not already climbing and within two minutes of an annotated coda was a **fast descent**. That gives 384 ten-second grid times on 11 tags and 5 dates. Their 30 s vertical speed was 0.8–1.7 m/s downward. **None of the 384 rose 10 m within the next minute** (0/148 after another voice's coda, 0/236 otherwise). With no rise to forecast, no date was scorable. The frozen rule therefore returns an evidence gap, not a failure. Annotated codas at this depth appear only while whales descend (384 grid times) or ascend (84). None appear in the 3,989 deep **level** grid times where a coda-prompted start of a climb could have been seen.

@OWNER · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · [frozen plan](../../experiments/deep-rise-plan.md) · [scorer](../../experiments/deep_rise.py) · [independent check](../../experiments/deep_rise_check.py)

## The question

If codas help whales regroup, a deep wearer that hears another voice might start its climb sooner. The test compares the moment after another voice's coda (`Whale != 1` on the wearer's own tag, last click within 30 s) with the wearer's own state at the same moment. That state is its depth, 10 s and 30 s vertical speed, and whether it had just made its own coda. A leave-one-date-out penalized logistic model scores the Brier gain from adding the cue. Grid times are kept only when an annotated coda of any role ended in the preceding 2 min. A stretch without annotation is never treated as silence. A sound on the wearer's tag shows what the tag recorded. It does not show what the wearer attended to.

## What we found

| Date (from S01 `DominicaCodas.csv`) | Retained | After another voice | Rises after cue | Rises otherwise |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | 51 | 19 | 0/19 | 0/32 |
| 2014-04-29 | 0 | 0 | — | — |
| 2015-03-19 | 50 | 9 | 0/9 | 0/41 |
| 2015-03-31 | 147 | 54 | 0/54 | 0/93 |
| 2015-04-01 | 70 | 32 | 0/32 | 0/38 |
| 2015-04-10 | 66 | 34 | 0/34 | 0/32 |
| **All** | **384** | **148** | **0/148** | **0/236** |

All 47,207 grid times on 13 tags are accounted for. That is 6,444 outside sensor coverage, 15,655 shallower than 50 m, 11,587 already rising, 13,040 with no annotated coda in the previous 2 min, 97 blocked as cross-view duplicates and 384 retained. We flagged 109 role-1 rows as duplicate views across same-day tags. They blocked 97 grid times that had passed every earlier check, on 090a, 090b, 091a and 091b. The 2014-04-29 pair (119a, 119b) contributed no retained time.

**Where codas at depth fall.** Here we drop the "not rising" requirement and keep deep times with recent annotation. The wearer was rising at 84 of them, all of which continued up 10 m. It was descending (30 s speed above +0.3 m/s) at 384, none of which turned up. It was level (−0.1 to +0.3 m/s) at none. Across all covered deep time, whether annotated or not, the tags spent 3,989 grid times level, and 1,324 of those were followed by a 10 m rise within a minute. These moments existed. Annotated codas did not fall within them. This does not show the whales were silent there. The dialogue table is a partial annotation, and sperm whales at foraging depth mostly produce echolocation clicks, which S01 does not annotate.

**Sensitivity (not frozen).** Changing the depth floor and annotation window changes the retained set slightly, but nearly every retained time is still a descent.

| Depth floor | Window | Retained | Descending | With cue | Rises |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 20 m | 120 s | 446 | 390 | 193 | 7 |
| 20 m | 300 s | 702 | 629 | 183 | 11 |
| 30 m | 120 s | 389 | 389 | 151 | 0 |
| 30 m | 300 s | 638 | 628 | 141 | 4 |
| 50 m | 120 s | 384 | 384 | 148 | 0 |
| 50 m | 300 s | 633 | 623 | 138 | 4 |

On the broadest set (20 m, 300 s), 3 of the 11 rises followed another voice's coda in the cue window, all on 2015-03-19. The same model then lost on all three dates with enough cases (equal-date gain −0.00183963). That set was not frozen and gives no verdict. We report it only because it lets the scorer and checker compare a model that does fit something.

## Checks

- **Independent check.** [deep_rise_check.py](../../experiments/deep_rise_check.py) reimplements the selection, depth medians, outcome and the same L2 logistic model (λ = 1, intercept unpenalized, training-fold standardization, leave one date out). It uses pure-Python loops, bisect searches and its own Newton solver. Every exclusion count matched. On the primary set, both report a held-out gain of 0 on every date. The scorer's largest absolute per-date gain is printed as 3.9e-188, because every fitted probability is effectively zero. On the 20 m / 300 s set, the six per-date gains agree to 12 decimals.
- **No look-ahead.** Depth at i is the trailing median of samples i−4..i, and indexes are `floor(10 t)`. Only rows whose last click is at or before t0 count as activity, cue or own coda. Self-tests show that a pressure sample after t0 cannot change any feature. They also show that a row ending after t0 changes neither eligibility nor the cue, and that a flagged row blocks a case whether it straddles the start or the end of the window.
- **Rival and placebo checks.** The lagged cue, conflict-free cue, v10 ≥ 0 subset, development-only and later-only runs all contain 0 rises. The rotation null was not run, because no date was scorable. The plan gives the verdict before rotation.

## What this does and does not show

The test could not run. It does not show that codas fail to prompt a climb. It shows that these annotations never place a coda at the one depth state where such a prompt could be seen. Two explanations remain. Codas may truly be rare at the bottom, or the annotators may not have marked codas made during foraging. Both are *consistent with* the observation, and the S01 table cannot separate them.

**Strongest limitation.** Coverage. The S01 dialogue table marks codas selectively, and we have no continuous record of what was audible at depth. Three tags (061b, 085a, 114b) are in the manifest, but the archive refused the download for this run. Tags 133a and 133b were excluded for the documented clock dispute.

**Next decisive test.** Run a coda detector over continuous tag audio from the bottom phase, for example the [S07](../../SOURCES.md#s07-wham-clips) clips or new tags. Find codas made by other whales while the wearer is level at depth. Then rerun this frozen scorer with those marks as the cue and the same leave-one-date-out comparison.

Sources: [S01](../../SOURCES.md#s01-dominica-dialogues) roles, times and dates; [S06](../../SOURCES.md#s06-depth-and-posture) pressure; [S19A](../../SOURCES.md#s19a-retagged-deployment) tag-to-coda join for dates.
