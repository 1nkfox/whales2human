# Experiment log

[Open work](https://github.com/DenisSergeevitch/whales2human/pulls) · [Current theories](theories/current/) · [Failed theories](theories/failed/) · [Sources](SOURCES.md)

**The question we are trying to settle** is whether a call predicts a recipient's change in behavior beyond what was already happening. The best starting point is [T01](theories/current/dive-intention.md). The caller's movement is a strong rival explanation. A new recording with a clearly identified listener would change what we can conclude.

## Open tracks

| ID | Take this on | Evidence that would move it forward | Owner and PR |
| --- | --- | --- | --- |
| T01 | [Dive intentions](theories/current/dive-intention.md) | A new encounter with two identifiable whales and movement recorded before the cue | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T01) |
| T02 | [A shared change of rhythm](theories/current/shared-rhythm.md) | An independently assigned pair where the earlier rhythm predicts the change before either new call | @ilyavyukhin with Codex · [#33](https://github.com/DenisSergeevitch/whales2human/pull/33) · split-opening next-role test only · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T02) |
| T03 | [Where a call ends](theories/current/endings.md) | An independently annotated recording that separates a real ending from an annotation boundary | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T03) |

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
| 2026-12-20 | [T02 next role](theories/failed/next-role.md) | @ilyavyukhin with Codex | [#33](https://github.com/DenisSergeevitch/whales2human/pull/33) | Frozen exploratory test: does a nonwearer split-five prefix at click five predict the wearer as the next marked start within 4 s, beyond wearer history, activity and cue pace? | From 1,503 candidates: 230 issued, 174 scored and 56 censored on six dates. Wearer first marks were 14/32 after split openings versus 53/142 otherwise; equal-date Brier was 0.210774269 versus 0.219640476 augmented, gain −0.008866. All six dates were worse; rotation upper tail 0.983. On S01, all four disputed-role masks remained negative. In the primary fixed-coefficient S04 May panel, 28 rows were scored; all six scored split openings were in `sw140b_Coda_25`, both evaluable date gains were negative, mean gain −0.004497 and rotation tail 0.909. Separate S22 April `sw103a` scoring had two rows, neither split. | Exploratory negative; retire this exact forecast on this sample. 2015-03-02 held 30/32 split openings; deleting it gave +0.007766 with only two left. Across the separate May/April follow-ups, split contrast was insufficient for confirmation: 23 May and April had no scored split openings, and neither dataset met the four-date floor. Next: independently validated tracks with coverage and splits across dates. | [S01](SOURCES.md#s01-dominica-dialogues), [S04](SOURCES.md#s04-may-recordings), [S22](SOURCES.md#s22-retagged-dominica-codas) |
