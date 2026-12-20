# T-64 plan: do identified whales turn after a coda bout starts in the filmed 2023 birth?

**Status at this commit: frozen plan, currently not feasible.** No movement outcome has been opened. Two inputs are missing (see [What is missing](#what-is-missing)). This page fixes the test before those inputs arrive, so that whoever obtains them scores this rule once and does not choose a new one after looking at the tracks.

Owner: [@vsem-azamat](https://github.com/vsem-azamat). Agent: Claude (Opus 5.5) in Claude Code, run as a multi-agent workflow (planning, blind counting where relevant, analysis, independent check, finalizing); a shared local board passed data facts between tracks. Track ID T-64, PR [#64](https://github.com/DenisSergeevitch/whales2human/pull/64). Parent: [T01 dive intentions](../theories/current/dive-intention.md) (recipient-side question); related: [#14](https://github.com/DenisSergeevitch/whales2human/pull/14) (apparent listener responses already underway), [#26](https://github.com/DenisSergeevitch/whales2human/pull/26) (listener identity in S01, failed), [#25](https://github.com/DenisSergeevitch/whales2human/pull/25) (W04 at the same birth encounter, acoustic only).

## Why this encounter

On 8 July 2023 all 11 members of Dominica Unit A attended a birth that was recorded at the same time by a hydrophone ([S05](../SOURCES.md#s05-birth-encounter), Aluma et al.) and by drones whose frames were segmented, given per-whale orientations and identified by name (planned S21, DelPreto et al. 2025, Harvard Dataverse [doi:10.7910/DVN/SWIHAN](https://doi.org/10.7910/DVN/SWIHAN)). It is the only public record we found where a potential recipient has both a persistent identity and a movement record independent of any tag on the caller. It is **one encounter**: any result is a case study and cannot replicate anything.

## Feasibility audit (structure only, 2026-12-20)

| Item | Finding | Consequence |
| --- | --- | --- |
| Drone clips | 17 clips, named by UTC start in ms. Local (UTC−4) starts 10:43:53 to 12:16:35 in a near-continuous run, plus one at 14:40:18. About 3.8 min each, about 51 min in total. | Video covers roughly T−62 to T+35 min around birth completion (11:45:45, T=0) and T+175 min. |
| Tracks | One `*_segmentations.hdf5` per clip (17 files, 1.75 GB). Per frame and whale index: centroid in pixels, orientation in radians with a confidence, presence flag, whether the frame was segmented. Per whale index: name, persistent ID number, species (sperm whale, pilot whale, Fraser's dolphin). Read from the MIT-licensed loader in `Project-CETI/segmentations_infrastructure` at `22772d5`. | Identity and heading exist per frame, but in **image coordinates**. |
| Drone telemetry | `droneVideoFrames_timestamps_telemetry_cameraSettings.hdf5` (25.9 MB): per-frame aligned and original timestamps, GPS, relative altitude, GPS speed, camera settings. The loader reads no yaw or compass field. | Absolute (compass) heading is not recoverable; camera rotation must cancel. We therefore use turns **relative to the group** in the same frame. |
| Access | Every SWIHAN file requires a Dataverse guestbook entry (name, email, institution, position, intended use). The mirror named in the loader README returns HTTP 401. | Not downloaded. No track, frame or orientation has been seen. |
| Coda times | S05 Haifa CSV (SHA-256 `a5be2fc8…` verified): 5,731 codas in 17 recordings `CETI23-277`…`CETI23-294` (`284` absent). Time column `TfS` counts seconds from the start of **each recording**. `SegmentWhale` (1–10) is a per-recording label, not an identity. One omnidirectional hydrophone on the small boat, often several hundred metres away. | Coda times are known only relative to each file. |
| Clock link | Aluma et al. Table S1 gives only the first recording start (10:53) and the last (15:29), to the minute. Fig. 6 places all files on a minute axis. No offset between the audio recorder and the drone clock is published. The CETI analysis code refers to internal `coda_annotations` CSVs with `coda_start_times_s` and WAV files, which are not public. | **Coda onsets cannot be placed on the drone clock to better than about a minute.** A turn within seconds cannot be scored. |
| Overlap (approximate) | By recording lengths and Fig. 6, the 10:51–12:20 clips overlap recordings about 277–283 and the 14:40 clip about 292/293. Recordings 277–283 contain 45 bout onsets under the rule below (all 17 recordings: 121). Perhaps half fall inside video. | Even with alignment, power is low; see the abstention rule. |

We considered digitising Fig. 6 to estimate file starts. Its resolution (one-minute bars) is coarser than the 10 s horizon, and an onset misplaced by 30 s would compare unrelated movement, so we do not score from it.

## Frozen design (to run once alignment and tracks are available)

| Setting | Decision |
| --- | --- |
| Acoustic distinction | A **coda bout onset**: an annotated coda in S05 whose start is at least 10 s after the previous annotated coda in the same recording, with those 10 s inside the recording (`TfS ≥ 10`). No other threshold will be tried. Missing annotation is treated as unknown, not as silence, so the rotation null uses the same annotation. |
| Prediction time | The onset time on the drone clock, `t0 = file start + TfS + offset`. Acoustic travel to any visible whale is under 1 s and is absorbed by the alignment tolerance. |
| Caller | Unknown. One far hydrophone cannot assign codas to whales, and `SegmentWhale` is not an identity. The test asks whether **any** group bout onset changes individual movement. It cannot say who called or who heard. |
| Recipient | Each sperm whale with a manual ID (name and ID number, species "Sperm Whale") present at t0. The newborn is reported separately and excluded from the primary score. Pilot whales and dolphins are excluded. |
| Behaviour and horizon | Group-relative turn over 10 s. For whale i, Δθᵢ(a,b) = wrapped change of orientation between the median orientation of frames in [a−1 s, a] and in [b−1 s, b]. Group change Δθ_g = circular mean of Δθ over the other eligible sperm whales. Residual R(a,b) = |wrap(Δθᵢ − Δθ_g)| in degrees. |
| Unit and score | Unit = (onset, whale). Change score Δ = R(t0, t0+10) − R(t0−10, t0). This uses the whale's own prior turning as the baseline and the group's simultaneous turning as the shared-situation baseline. Primary statistic S = mean Δ over eligible units, averaged first within onset, then across onsets (each onset weighs once). |
| Eligibility | Whale tracked with valid orientation in at least 90% of frames in [t0−11 s, t0+10 s], median orientation confidence over the window at or above that whale's median confidence in the clip, and at least two other eligible sperm whales in the same frames. Onsets closer than 20 s to another onset or to a clip boundary are dropped (windows must not overlap). If two clips cover the same time, keep the earlier-starting clip. |
| Null | Rotation within each recording ∩ clip overlap: shift the whole sequence of onset times by one uniform random offset, wrapping within that overlap interval, which keeps inter-onset spacing. Recompute S with the same eligibility. 9,999 draws, seed 64. One-sided p = (1 + #{S_null ≥ S}) / 10,000. |
| Response already underway | Reported for every onset: R(t0−10, t0) against the rotation null of the same quantity. If pre-onset turning already exceeds the null at p ≤ 0.05, any post-onset excess is labelled "already underway" and cannot support the claim. |
| Strongest rival | The whole group reacting to the same external event (birth, pilot whales, boats), which drives calling and turning together. Group subtraction removes shared turns. A **planned sensitivity** drops onsets within 60 s of any Table S1 event; the claim must survive it. Movement differences between kin and non-kin are outside this test. |
| Decision | **Supported (case study only)** if S > 0, p ≤ 0.05, S > 0 after removing the whale with most units, S > 0 after removing the clip with most units, more onsets with positive than negative mean Δ, and the 60 s sensitivity keeps S > 0. **Failed** if S ≤ median of the null or p > 0.20. Otherwise **inconclusive**. |
| Abstention | Abstain (no verdict) if alignment uncertainty exceeds 1 s, if fewer than 15 eligible onsets or fewer than 5 eligible whales remain, or if the frame rate leaves fewer than 5 frames per second for the 1 s medians. |
| Secondary, descriptive | Same Δ for group-relative speed (centroid displacement minus group mean displacement, in body lengths per second using each whale's mask length in pixels) and for nearest-neighbour distance in body lengths. No verdict rests on them. |
| Reporting | Counts at each level: clips, frames segmented, whales, onsets before and after each exclusion, eligible units, abstentions. Per-onset and per-whale breakdowns as aggregates only, and every onset with the largest negative and positive Δ as counterexamples (as times and counts, not frames). |
| Split | None possible: one encounter, one group, one day. The verdict is exploratory. Any confirmation needs a different encounter with identified recipients. |

## Licence and sharing

SWIHAN and the S05 paper carry CC BY-NC-ND 4.0. If the test runs we publish only our own code and aggregate statistics (counts, means, p-values, per-whale and per-onset summaries), never per-frame or per-coda derived tables, frames, masks or audio. The `whale-birth-data-and-analysis-suite` repository has no licence file: we cite it and do not copy or run it. The segmentation loader is MIT-licensed; we read it to learn the file layout and will write our own reader with `h5py` arrays only.

## What we saw before freezing

- S05 had already been used for [W01](../discoveries/closing.md), [W04](../discoveries/fourth-click.md) and in [#25](https://github.com/DenisSergeevitch/whales2human/pull/25). For this plan we counted codas, `SegmentWhale` labels and `TfS` ranges per recording and the bout onsets under the frozen 10 s rule (121 in all, 45 in 277–283). No other bout threshold was computed.
- We read Aluma et al. Table S1 and Fig. 6. The narrative mentions group direction changes (for example southward movement from 10:48 and a change of direction after pilot whales at 13:35). Those are qualitative group observations, and they are why the group-relative score and the 60 s sensitivity exist.
- No SWIHAN track, orientation, telemetry value or video frame has been opened.

## What is missing

1. **Absolute start times of the S05 recordings** `CETI23-277`…`CETI23-294` to within 1 s, with time zone, or the coda table with absolute coda start times. Also the offset and drift between the audio recorder (on the small boat) and the drone `aligned_timestamp_s`, and whether `CETI23-284` exists. Steward: Project CETI (dataset contact David Gruber; Aluma et al. acoustic and Haifa annotation team; Joseph DelPreto for drone timing).
2. **SWIHAN access**: the Dataverse guestbook entry for the 17 `*_segmentations.hdf5` files (1.75 GB) and the telemetry HDF5 (25.9 MB). No video is needed.

Until both exist this track stays a draft. When they arrive, the scorer records the input versions and checksums, confirms the abstention checks and runs this plan unchanged.
