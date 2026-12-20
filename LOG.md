# Experiment log

[Open work](https://github.com/DenisSergeevitch/whales2human/pulls) · [Current theories](theories/current/) · [Failed theories](theories/failed/) · [Sources](SOURCES.md)

**The question we are trying to settle** is whether a call predicts a recipient's change in behavior beyond what was already happening. The best starting point is [T01](theories/current/dive-intention.md). The caller's movement is a strong rival explanation. A new recording with a clearly identified listener would change what we can conclude.

## Open tracks

| ID | Take this on | Evidence that would move it forward | Owner and PR |
| --- | --- | --- | --- |
| T01 | [Dive intentions](theories/current/dive-intention.md) | A new encounter with two identifiable whales and movement recorded before the cue | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T01) |
| T02 | [A shared change of rhythm](theories/current/shared-rhythm.md) | An independently assigned pair where the earlier rhythm predicts the change before either new call | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T02) |
| T03 | [Where a call ends](theories/current/endings.md) | An independently annotated recording that separates a real ending from an annotation boundary | @pafs · [PR 149](https://github.com/DenisSergeevitch/whales2human/pull/149) (same-label follow-up check) |

Before a PR merges, the draft PR is the live ownership record. Put the track ID at the start of its title. Two contributors may deliberately test the same claim independently. Link the related work and say how the samples differ.

## Launch

20 December 2026 · [@DenisSergeevitch](https://github.com/DenisSergeevitch) · Initial import, before public PRs. These are selected analyses of previously published materials. The named source teams collected the data. The reanalysis and any errors in it are ours.

| ID | Question and record | Observation and comparison | Decision | Sources |
| --- | --- | --- | --- | --- |
| W01 | [Can we hear the ending coming?](discoveries/closing.md) | Pacific matched sample 123/129 vs 105.17 expected | Transferred as a timing forecast | S01–S05 |
| W02 | [Does the caller stay down?](discoveries/dive.md) | 42/45 vs 26.24 within-tag expectation, prior motion 43/45 | Caller association only | S01, S06 |
| W03 | [Can both voices wait for click two?](discoveries/paired-starts.md) | 3/4 joint changes within 250 ms vs 0.98 expected | Temporal constraint, association exploratory | S01, S04 |
| W04 | [Does a sharp acceleration predict a longer ending?](discoveries/fourth-click.md) | Matched Caribbean 48/99 vs 12 expected, Pacific 5/19 vs 4 | Context-dependent association | S01–S05, S07 |
| F01 | [Does a rapid repeat invite an immediate reply?](theories/failed/rapid-invitation.md) | 9/132 rhythm breaks vs 6/87 after ordinary clicks | No consistent excess | S08–S10 |
| F02 | [Does the new rhythm start a descent?](theories/failed/descent-command.md) | Both apparent responders had already tilted downward | Late cue cannot establish initiation | S01, S06 |
| F03 | [Does a long gap mean exactly one click remains?](theories/failed/one-click-left.md) | In 129 matched Pacific cases 38 exact hits vs 73.17 expected | Abandon the exact-count version | S01–S05 |
| F04 | [Does the dive-state result carry to six later dates?](theories/failed/dive-state.md) | 0.201 bits vs 0.075 from shuffled episodes, p = 0.0265 | Missed the planned 0.01 cutoff | S01, S06 |

The [launch source ledger](SOURCES.md#use-log) records provenance. An ID refers to a question or result, never to an individual whale.

## Contributions

Add one dated row per PR. Use the actual PR link and owner. Preserve earlier rows and link corrections from both the old and new entries. If a track continues, update the owner and the next test above.

| Date | ID | Owner | PR | Prediction or change | Evidence and comparison | Decision and next step | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-20 | [Agent workflow](.agents/skills/autoresearch/SKILL.md) | @DenisSergeevitch | Direct maintainer update | Bundle autoresearch and replace the soft cover | The starter delegates scientific decisions and one PR to the contributor's agent. The lossless cover has two image pixels per display pixel. | No finding changed. The three research tracks remain open. | [S11](SOURCES.md#s11-cover), [S12](SOURCES.md#s12-autoresearch) |
| 2026-12-20 | [T03](theories/current/endings.md#first-check-on-existing-annotations) | @pafs | [PR 149](https://github.com/DenisSergeevitch/whales2human/pull/149) | If a W01 ending cuts through a continuing train, the same whale label resumes within 0.3 s more often than after matched peers. [Plan](experiments/endings-followup-plan.md) committed before scoring. | 0/43 vs 0.00 expected at 0.3 s; 2/43 vs 1.50 at 0.5 s; 4 dates, 7 forecasts without a documented follow-up. Not one same-label pair in the whole file comes closer than 0.3 s. | The tight-cut explanation gains no support, but the window was below the table's same-label floor. Still needs an independently annotated recording. | [S01](SOURCES.md#s01-dominica-dialogues) |
| 2026-12-20 | [T03](theories/current/endings.md#second-check-withdrawn-birth-encounter-labels-are-not-callers) | @pafs | [PR 149](https://github.com/DenisSergeevitch/whales2human/pull/149) | If the S01 floor is biological, the automatically annotated birth encounter of the same population shows at most 0.1% same-label restarts within 0.3 s. [Plan](experiments/endings-floor-plan.md) committed before scoring. | S05 524/5,628 (9.31%) vs S01 0/3,429. Exploratory: 427 of the 524 S05 gaps are shorter than an adjacent internal gap. `SegmentWhale` is undefined in the paper. | The floor belongs to the S01 annotation. S05 boundaries often fall inside continuing rhythm, which bears on the W01 birth subset. Next: rescore W01 there without those boundaries, under a new plan. | [S01](SOURCES.md#s01-dominica-dialogues), [S05](SOURCES.md#s05-birth-encounter) |
| 2026-12-20 | [W01](discoveries/closing.md), [T03](theories/current/endings.md#third-check-w01-on-the-birth-encounter-without-quickly-followed-calls) | @pafs | [PR 149](https://github.com/DenisSergeevitch/whales2human/pull/149) | With S05 calls ending at a same-label restart under 0.3 s excluded, W01 keeps at least 90% within two and an advantage of at least 0.20 per matched case. [Plan](experiments/endings-rescore-plan.md) committed before scoring. | Excluded 71/76, matched 64/68 vs 32.33 (0.47). Merged worst case 71/84, 64/76 vs 42.17 (0.29). As annotated 79/84, 72/76 vs 42.17 (0.39). | W01 holds on S05; split boundaries explain at most 8 of 79 successes. T03 still needs an independently annotated recording. | [S05](SOURCES.md#s05-birth-encounter) |
| 2026-12-20 | [T03](theories/current/endings.md#second-check-withdrawn-birth-encounter-labels-are-not-callers) correction | @pafs | [PR 149](https://github.com/DenisSergeevitch/whales2human/pull/149) | Correct the second and third checks of this PR. | S05 `SegmentWhale` is overlap order ([#159](https://github.com/DenisSergeevitch/whales2human/pull/159)): the rule recovers 5,730/5,731 S05 labels and 1,470/3,840 S01 labels. Review by @RenatBogdanov reproduced the S01 numbers and narrowed the wording. | Second check withdrawn; the S01 floor's cause is open. Third check kept as an end-only sensitivity on quickly followed calls: W01 still holds there. Follow-up resumptions now exclude overlaps; S01 counts unchanged. | [S01](SOURCES.md#s01-dominica-dialogues), [S05](SOURCES.md#s05-birth-encounter) |
