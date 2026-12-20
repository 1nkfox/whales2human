# T-64 · Do identified whales turn after a coda bout starts in the filmed 2023 birth?

**Status: open, blocked on data.** The test is fixed in a [frozen plan](../../experiments/birth-listeners-plan.md) (first commit [`d41ffea`](https://github.com/vsem-azamat/whales2human/blob/d41ffea/experiments/birth-listeners-plan.md)). It has not run. No movement outcome has been opened. Owner [@vsem-azamat](https://github.com/vsem-azamat), PR [#64](https://github.com/DenisSergeevitch/whales2human/pull/64). Parent: [T01](dive-intention.md).

**Question.** When a coda bout starts during the 8 July 2023 birth, does each identified sperm whale in the drone frame turn more, relative to the rest of the group, in the next 10 s than in the 10 s before?

**Why this encounter.** It is the only public record we found with both a coda annotation ([S05](../../SOURCES.md#s05-birth-encounter)) and drone tracks that give named whales a per-frame position and orientation ([S21](../../SOURCES.md#s21-birth-drone-tracks)). The recipient's movement is measured independently of any tag on the caller. It is one encounter, one group and one day, so any result is a case study and cannot replicate anything.

## What is missing

| # | Missing input | Why it blocks the test | Who holds it | State on 2026-12-20 |
| --- | --- | --- | --- | --- |
| 1 | Absolute start time, to 1 s or better and with time zone, of each S05 recording `CETI23-277` … `CETI23-294`. Or the coda table with absolute coda start times (the internal `coda_annotations` files with `coda_start_times_s` named in the [S22](../../SOURCES.md#s22-birth-cooperation) code). Plus the offset and drift between the audio recorder on the small boat and the drone `aligned_timestamp_s`, and whether `CETI23-284` exists. | S05 times (`TfS`) count from the start of each recording. The paper gives only the first (10:53) and last (15:29) start, to the minute, and its Fig. 6 uses a minute axis. A 10 s horizon cannot be scored from a clock that is uncertain by about a minute. | Project CETI. Dataset contact David Gruber. Acoustic analysis: Aluma et al. Annotation: the University of Haifa team (Roee Diamant, Guy Gubnitsky). Drone timing: Joseph DelPreto. | Not public. A request to Project CETI has been drafted; it had not been sent when this page was written. |
| 2 | The 17 `*_segmentations.hdf5` files (1.75 GB) and `droneVideoFrames_timestamps_telemetry_cameraSettings.hdf5` (25.9 MB) from [S21](../../SOURCES.md#s21-birth-drone-tracks). No video is needed. | They hold the per-frame centroids, orientations, presence flags and identities. | Harvard Dataverse, public under CC BY-NC-ND 4.0, but every download requires a guestbook entry (name, email, institution, position, intended use). | Not downloaded. The guestbook needs the owner's own details. Access alone does not unblock the test without item 1. |

We rejected digitising Fig. 6 as a substitute for item 1: its one-minute bars are coarser than the 10 s horizon, and an onset misplaced by 30 s would compare unrelated movement. Item 2 has a separate limit that does not block the test: the telemetry read by the public loader has no drone yaw or compass field, so headings exist only in image coordinates and the plan uses turns relative to the group.

## The test that runs when both arrive

The scorer records the input versions and checksums, checks the abstention rules and then runs the [frozen plan](../../experiments/birth-listeners-plan.md#frozen-design-to-run-once-alignment-and-tracks-are-available) once, unchanged:

- **Event.** S05 coda bout onset: a coda at least 10 s after the previous annotated coda in the same recording, with `TfS ≥ 10`. Caller unknown; one far hydrophone cannot assign codas to whales.
- **Recipient and unit.** Each manually identified sperm whale present at the onset, newborn reported separately. Unit = (onset, whale), averaged within onset first.
- **Score.** Δ = R(t0, t0+10 s) − R(t0−10 s, t0), where R is the absolute difference between the whale's turn and the circular mean turn of the other eligible sperm whales.
- **Null.** Onset times rotated within each recording-by-clip overlap, keeping spacing, 9,999 draws, seed 64.
- **Already underway.** Pre-onset turning tested against the same null. If it is already elevated, a post-onset excess cannot support the claim.
- **Strongest rival.** The whole group reacting to one external event (the birth, pilot whales, boats). Group subtraction removes shared turns, and the claim must survive dropping onsets within 60 s of any event in Aluma et al. Table S1.
- **Abstain** if alignment is worse than 1 s, fewer than 15 eligible onsets or fewer than 5 eligible whales remain. **Supported (case study only)**, **failed** and **inconclusive** are defined in the plan.

**Expected power is low.** S05 has 5,731 codas in 17 recordings and 121 onsets under the rule; 45 fall in the recordings that roughly overlap the video (`CETI23-277` … `283`). The drone clips cover about 51 minutes, so perhaps 20 onsets fall inside the video, before any eligibility rule. [`birth_onsets.py`](../../experiments/birth_onsets.py) reproduces these counts. A null result from about 20 onsets would be weak evidence of absence.

**What would change our minds?** If turns after onsets do not exceed rotated onsets, or the turn had begun before the onset, the coda adds nothing beyond the group's own motion in this encounter. A supported result would still leave the caller, the listener's hearing and intent unknown, and would need a different encounter with identified recipients before it could count as replicated.

[Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
