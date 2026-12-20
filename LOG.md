# Experiment log

[Open work](https://github.com/DenisSergeevitch/whales2human/pulls) · [Current theories](theories/current/) · [Failed theories](theories/failed/) · [Sources](SOURCES.md)

**The question we are trying to settle** is whether a call predicts a recipient's change in behavior beyond what was already happening. The best starting point is [T01](theories/current/dive-intention.md). The caller's movement is a strong rival explanation. A new recording with a clearly identified listener would change what we can conclude.

## Open tracks

| ID | Take this on | Evidence that would move it forward | Owner and PR |
| --- | --- | --- | --- |
| T01 | [Dive intentions](theories/current/dive-intention.md) | A new encounter with two identifiable whales and movement recorded before the cue | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T01) |
| T02 | [A shared change of rhythm](theories/current/shared-rhythm.md) | An independently assigned pair where the earlier rhythm predicts the change before either new call | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T02) |
| T03 | [Where a call ends](theories/current/endings.md) | An independently annotated recording that separates a real ending from an annotation boundary | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T03) |
| T-64 | [Turns after a coda bout at the 2023 birth](theories/current/birth-listeners.md) | Absolute start times (≤1 s) of the S05 birth recordings or absolute coda times, the recorder-to-drone clock offset, and the guestbook-gated SWIHAN drone tracks; then run the [frozen plan](experiments/birth-listeners-plan.md) once | [@vsem-azamat](https://github.com/vsem-azamat) · [#64](https://github.com/DenisSergeevitch/whales2human/pull/64) (draft, waiting for data) |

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
| 2026-12-20 | [T-64](theories/current/birth-listeners.md) | [@vsem-azamat](https://github.com/vsem-azamat) | [#64](https://github.com/DenisSergeevitch/whales2human/pull/64) | After an S05 coda bout onset (≥10 s after the previous coda), does an identified sperm whale in the drone frame turn more, relative to the other whales, in the next 10 s than in the 10 s before, beyond onset times rotated within the same recording and clip? Plan frozen at `d41ffea` before any track was opened. | Not scored. Feasibility audit: S05 times count from each recording's start, and only the first and last recording starts are published, to the minute, so coda onsets cannot be placed on the drone clock to within 1 s (the plan's abstention limit). The drone tracks are behind a Dataverse guestbook and were not downloaded. Structure only: 17 drone clips (about 51 min), 5,731 codas in 17 recordings, 121 onsets, 45 in the recordings that roughly overlap the video (independently recounted by `birth_onsets.py`). | **Evidence gap; no verdict.** No discovery changed. Next: obtain the recorder start times and clock offset from Project CETI and the SWIHAN tracks, then run the plan unchanged. Expect about 20 onsets in one encounter: a low-powered case study, not a replication. | [S05](SOURCES.md#s05-birth-encounter), [S21](SOURCES.md#s21-birth-drone-tracks), [S22](SOURCES.md#s22-birth-cooperation) |
