# Caller ground-truth screen (Stage 1 Hear, `settled`)

Owner: @aklto. Agent: Claude Opus 5.5 (Claude Code). Plan:
[caller-truth-screen-plan.md](caller-truth-screen-plan.md), committed before
this page. Date of all checks: 22 December 2026.

**Verdict: no usable open collection found.**

- Of the 11 candidates, 10 were decided and none passes U1–U5. The Harvard
  Dataverse search (candidate 6) could not be completed: HTTP 504 twice, then
  403 on the rerun after review.
- Among the candidates checked, no open sperm-whale coda collection fixes the
  caller of each coda by something other than the coda's own clicks.
- Stage 1 `settled` cannot be tested on these public data. The progress bar
  does not move.

One new, verified fact came out of the screen. The Gero, Whitehead & Rendell
(2016) identity-cue workbook can be downloaded openly from its Zenodo mirror.
Most of its caller labels are already in S01's `IDN`: no ID conflicts, but
195 of its 1,701 labels are not in S01 (post hoc count, below). All of them
rest on the same IPI-based method. *(Wording corrected post hoc after review.
The first version said the labels "are already in S01".)*

## Criteria (from the plan)

| | Criterion |
| --- | --- |
| U1 | Physeter codas with a per-coda caller label |
| U2 | The label is independent of the coda's clicks (array fix matched to tracked or seen whales, simultaneous tags with a direct-path test, or drone/video). IPI matching, single-tag focal labels and photo-ID of who was present do not count. |
| U3 | Openly downloadable, no login, guestbook, token or request |
| U4 | At least 2 encounter dates; overlap with S01, S19A, S04, S05 and S06 stated |
| U5 | Needed files under 5 GB |

## Results per candidate

| # | Candidate | U1 | U2 | U3 | Decides |
| --- | --- | --- | --- | --- | --- |
| 1 | Dryad ck4h0 / Zenodo 4963528, Gero et al. identity cues | yes: 1,701 of 4,116 rows have `WhaleID` (17 whales) | **no**: "photo-identification and acoustic size measurement" (IPI) | Dryad: API 401 "must have current bearer token", web 403. **Zenodo mirror: open**, CC0, same MD5 | U2. The Dryad original also fails U3; the Zenodo mirror passes it. 4,056 rows are already in S01 (below). |
| 2 | Mendeley msvscjgtfp v2, Jacobs et al. 2024 | no | no | yes | Root holds 57 files: 30 deployment-1 array WAVs (13 April 2018) and 27 prh tag files (2014–2016). Deployments 2–5 are not in the release ("available upon request"). No tag shares the array date, and nothing carries caller labels. |
| 3 | S64D Dataverse SWIHAN (birth drone) | no (the coda tables with absolute times are internal, per S64C) | possible (drone) | no (guestbook) | Already recorded. Nothing new. |
| 4 | Hugging Face `orrp/DSWP` (WhAM) | no | no | yes | 1,501 WAVs plus README and .gitattributes. No label file. Same material as S07. |
| 5 | Zenodo search (42 hits, both pages read) | — | — | — | Screened by title and licence; two records opened. Of those, only 4963528 (= #1) holds caller-labelled codas. 25462167 (Tatsis 2026, "acoustic receiver data") is **simulated** pressure traces. The rest are articles, unit- or clan-level data, or non-Physeter. |
| 6 | Harvard Dataverse search | — | — | — | HTTP 504 on two tries, then 403 on the post hoc rerun. **Not decided** (claim limit). |
| 7 | Dryad search "sperm whale coda" | — | — | — | 3 hits: ck4h0 (#1), 53g73 (Atlantic clans, unit level), 8jj26 (Galápagos turnover, no caller). |
| 8 | Project CETI GitHub (26 repositories) | no | no | yes | Data repositories: avatars-data (click bearings and surfacings, already S987A, no codas), coda-vowel-phonology (single-tag focal labels, already recorded), sw-combinatoriality (S01), galapagos-spectral-properties and the mesoscale-movement and birth suites. Coda-detector and Click-separator are acoustic separation *tools*, not truth. |
| 9 | Oliveira et al. 2016, Azores DTags (802 codas, 5 tags) | yes | no (stereo-tag focal is single-tag acoustics) | no data statement found | U2, U3 |
| 10 | NOAA SEFSC Gordon Gunter 2025 Gulf survey (towed array, drones, a tagged whale) | unknown | possible | no (analysis pending, no release) | Request lead |
| 11 | S1346A (MAMBAT, NEMO), S1337A, #1425 SDCLDE15 | no | no | on request or no labels | Rechecked by citation only. Nothing new. |

## The identity-cue workbook (candidate 1) in detail

[gero2016_identity_load.py](gero2016_identity_load.py) verifies SHA-256
values, reproduces the published counts and matches each row to S01:

```sh
python3 -I experiments/gero2016_identity_load.py DATA_DIR
```

Output:

```text
S24G/gero2016_identity_cues_ici.xlsx: OK
S01/DominicaCodas.csv: OK

rows 4116; coda names 22; excluding NOISE 21 types, 3876 codas
1+1+3 1512, 5R1 1007: 0.612 of all rows, 0.650 of typed codas
assigned to a whale (WhaleID != 0): 1701 codas, 17 whales; units 9; dates 78; years [2005, 2007, 2008, 2009, 2010]

matched to S01: 4056/4116 rows (4 with >1 S01 candidate); S01 dates 97
  different ID: 0
  same ID: 1506
  workbook assigned; S01 IDN 0: 143
  workbook unassigned; S01 IDN 0: 2323
  workbook unassigned; S01 IDN set: 84
```

- **Published counts reproduced.** The abstract gives 21 coda types, with
  1+1+3 and 5R1 making up 65% of codas. The workbook has 21 named types once
  `NOISE` is excluded, and 1,512 + 1,007 = 0.650 of the 3,876 typed codas.
  Over all 4,116 rows including noise, the share is 0.612. The abstract's
  "nine units" also matches (9 `Unit` values).
- **Not independent of S01.** 4,056 of 4,116 rows (98.5%) match an S01
  DominicaCodas row exactly on date, click count, duration and all nine ICIs.
  Where both files name a whale, they agree on all 1,506 codas; no match has
  two different IDs. The workbook names a whale for 143 matched codas that S01
  leaves at `IDN` 0. S01 names one for 84 that the workbook leaves unassigned.
  The 60 unmatched rows were not examined.
- **Why it cannot settle Stage 1.** The labels rest on photo-ID of who was
  present plus "acoustic size measurement", i.e. the coda's own inter-pulse
  interval. A test of an IPI-based caller rule against these labels would
  be circular. That is exactly the rival `settled` has to exclude.

## Post hoc after review

An independent reviewer read the committed branch. The changes below follow
that review. The earlier output above is unchanged.

1. **Labels not in S01.** The loader now also prints the named codas among
   the 60 unmatched rows:

   ```text
   post hoc: unmatched rows with a WhaleID 52; workbook labels not in S01 195 of 1701
   ```

   So 143 + 52 = 195 workbook labels (11%) are absent from S01. They use the
   same photo-ID + IPI method, so U2 still fails.
2. **Comparison with the abstract, qualified.**
   - The abstract says "six years". The workbook has five distinct years
     (2005, 2007–2010).
   - The 65% matches only when `NOISE` rows are excluded. That denominator
     was chosen after seeing 0.612 over all rows.
   - 4,116 is the workbook's row count, not a published figure.
   - "21 coda types" and "nine units" match without qualification.
3. **Rows 5 and 7 were screened by title, not opened.** Only Zenodo 4963528
   and 25462167 were opened. Unopened records include:
   - 5009858 and 5016564 (Dryad mirrors of Atlantic clan and Galápagos
     turnover data; Dryad 53g73 and 8jj26 are the same);
   - 24578502 (coda vowels);
   - 22292130 and 22293586 (audits of a public coda corpus).

   Their titles and dates suggest reanalyses of existing collections, not new
   field caller truth. That remains unverified.
4. **Row 2 evidence.**
   - The screen script now fetches the Mendeley v2 description. It reads:
     "The other four deployments used in the above publication are also
     available upon request, but not included here due to data storage
     limitations."
   - Subfolders were not enumerated. The root listing holds all 30 array
     WAVs and 27 prh files.
   - The 30 deployment-1 WAVs alone are about 5 GB, at the U5 limit.
5. **Row 8 evidence.** The script now lists the avatars-data tree (commit
   `b8b728e2`). It has 652 entries in folders `Feb24_Dominica_Data`,
   `data_from_experiment_Nov23`, `dswp_parsed_data` and `sensing_module`, and
   0 paths containing "coda". The other row-8 content notes, and rows 3, 9
   and 10, rest on existing SOURCES.md entries or published pages. The
   script does not reproduce them.
6. **Overlap (U4).** Only S01 overlap was computed. The workbook's years
   (2005–2010) do not overlap S19A, S04, S05 or S06 (2014–2023).
7. **Steps beyond the plan.** The plan did not propose downloading the S24G
   workbook, its S01 row matching (keys rounded to 3 decimals) or the
   comparison with the abstract. All three are exploratory checks done after
   the plan commit.
8. **Related open PRs added.**
   - #1064 and #1030 localize sources on the S09 WhaleSonic buoys from the
     clicks themselves. Without tracked or seen animals that is not U2 truth,
     but S09 with visual records would be.
   - #1576 packages a frozen test for a data holder to run on unreleased
     data. That is a model for request 1 or 4 if the files cannot be shared.

## Request drafts

U2 data exist only on request. Drafts for a human to send (recipient role
and exact data) are kept locally in `NOTES-data-who-requests.md` and are not
committed. They ask for:

1. **Jacobs et al. 2024:** vertical-array deployments 2–5, plus any
   simultaneous tags or visual records.
2. **The Project CETI drone and acoustics team:** a coda list for the birth
   encounter with drone-based emitter or position labels.
3. **NOAA SEFSC:** the 2025 Gulf towed-array windows that overlap drone
   footage or the tagged whale.
4. **The Oliveira/Azores tag team:** whether any of the five 2016 tags were
   deployed at the same time on whales of one group.

## Claim limits

- This is a metadata screen of fixed candidates, not proof that no open copy
  exists anywhere.
- The Harvard Dataverse search failed (HTTP 504 twice).
- The criteria were written after first looks at three candidates (stated in
  the plan).
- The Zenodo search used one query string. Different wording might find more.
  Its 42 hits were screened by title and licence. Only 4963528 and 25462167
  were opened. The 2026 titles that look like reanalyses of public codas
  were not opened.
- Caller attribution in S01 and the workbook was not audited row by row. We
  rely on the published method statement.

## Repeat

```sh
python3 -I experiments/caller_truth_screen.py DATA_DIR/caller-truth-screen
python3 -I experiments/gero2016_identity_load.py DATA_DIR
```

`DATA_DIR` is a folder outside the repository.

The first command needs network access and prints HTTP status and listings.
Endpoint responses can change over time. The second needs the two inputs
listed in [inputs.sha256](inputs.sha256). The workbook comes from
`https://zenodo.org/records/4963528` (file of 353,910 bytes, MD5
`dfc4170c0a63da879c548472ceef8acc`).
