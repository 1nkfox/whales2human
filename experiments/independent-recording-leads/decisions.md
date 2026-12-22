# Retrieval decisions

22 December 2026 · @hey-dmitri with OpenAI Codex · [#1575](https://github.com/DenisSergeevitch/whales2human/pull/1575)

Plan at 7f298451a85b8b8f978975feb5d6788cf9be8650. The first screen was conducted on catalog metadata, never presumed recipient behavior. No audio or trajectory outcomes have been accessed.

| Step | Check | Decision |
| --- | --- | --- |
| Planned | 2019 SoundWave converted WHOI metadata, exact names and observation-date interval; original paper/collection | 91 dated cuts in two prefixes. 86 sperm-labelled dates missing across the whole catalog. 76 keyword notes on one prefix, no vocal animal IDs or signal position times. No qualified pair. |
| Post-count robustness | Check repeat notes, tape cues, summed cut duration, Dominica label, 2018 conversion, independent parser | 4 distinct tag-related notes/cues in the 76 records, not independent observations. 91/91 date-window IDs match in 2018 and 2019. Any unknown-date record stays unclassified. |
| Planned | HydroMoth release and article methods/availability | No individual movement product in release description. Metadata only; direct Zenodo response 403. No inference from click clips alone. |
| Planned | Pinned AVATARS Git tree and author paper | 7 historical files on 6 dates but the acoustic bearings on interpolated historical tracks were simulated; no independent forecast. 4 real date files already used by #987. |
| Extra catalog search, not preregistered | DataCite query title/subject species plus video/drone/visual/camera/photogrammetry/sonar/transponder (30 DOI entries, includes duplicate versions and irrelevant species), similarly simultaneous/multiple/paired/synchronized (12 entries), and title 2025–26 (194 entries, first 100 inspected). Search was current as of 22 Dec, not an exhaustive catalog. | NOAA GU14-04 report among video results; followed up GU12-02 and InPort. Neither source supplied verified paired streams. Other candidates duplicate known AVATARS/S130, WhaleSonic or unrelated fossil, molecular, occurrence and model data. |
| Additional after finding NOAA report | Public GCS top bucket and SEFSC Gulf prefixes; metadata of all five described deployments | 0/5 match cruise date coverage. Do not equate any passive-acoustic archive with these same cruises. |
| Additional after Watkins surname/title search | 2026 ray-tracing preprint, Sec. IV | AUTEC reused benchmark and simulated depth; no actual independent trajectories. |
| Additional recheck | S130 paper Data Availability and official endpoints | CIANSCAPE 503, Zenodo API 403, DataCite 404. Distinguish access error from nonexistent data; prior maintainer obtained a table. |

Technical correction: initial attempt to use `json.load` on the compressed 2019 catalog failed with Extra data (concatenated JSON, not an array). Replaced it with a raw-decode stream; the independent parser subsequently used the root-level closing braces instead. No results came from the failed command.

Input integrity: compressed catalogue SHA-256s pinned in scripts and report, NOAA metadata exact digests in `noaa-audit.py`, papers in the source ledger. The AVATARS tree is pinned by git commit, and checked for truncation. For the other archive status checks, HTTP results are environment/time-specific; a failed connection is not a negative biological test.

Retrieval priorities: seek paired sonar logs/continuous audio for 91003 and 91012; then NOAA GU14-04 two-tag dates if independent motion resolution permits; revisit unspent Mauritius audiovisual scenes with true visual outcomes. Do not treat unknown identity, clock or coverage as yes. The project already has #1230 and #1476 broader audits. No more of the four S160W pairs scored. No external outreach has been sent.

- After the original pass, identified S1575G and added a metadata-only audit at the original gate. Separate parsers agree; no behavior score or selection based on outcome. 38 snapshot-time groups with multiple labels on 12 dates; no raw media, caller/clock or independent continuous movement verified. Original group-follow video and contemporaneous acoustic logs are the highest priority new request.
