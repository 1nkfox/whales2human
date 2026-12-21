# Reproduce the three-role order and omission checks

[Study](../../theories/current/three-role-order.md) · [Control plan](coordination-plan.md) · [Missing-start plan](missing-voices-plan.md)

Use Python 3.12 with NumPy 2.3.5 and openpyxl 3.1.5. Run from the repository root. D is an external input directory. O is a new output directory. The scripts check the three source hashes and write derived tables. No manual annotation, audio or external alignment table is needed.

```sh
sh experiments/three-order/replay.sh "$D" "$O"
```

## Inputs and credit

Field collection and attribution by the Dominica Sperm Whale Project. Original terms apply. No original data are distributed here.

- In D put [S19A, Assayag, Gero, Paradise and Diamant (2026)](../../SOURCES.md#s19a-retagged-deployment), the [pinned retagging](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv) under its original filename. Use tag-local times, roles, REC, duration, click counts, inter-click and inter-pulse intervals. Separate data terms are unclear.
- Put [S01, Sharma et al. (2024)](../../SOURCES.md#s01-dominica-dialogues), [sperm-whale-dialogues.csv](https://github.com/Project-CETI/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv), in D/S01. Recheck adjacency and compare tag views.
- In D put [S82R, Diamant, Gruber, Gero and Beguš (2026)](../../SOURCES.md#s82r-recording-identifiers), [Results.xlsx](https://github.com/Project-CETI/Database-for-ship-noise/blob/3c0fe9dc49c08c315995ae92e4de9045e07f2b82/Results.xlsx). Read allcodas for timing, roles, click counts and recording boundaries. No standalone license identified. These releases reuse observations.

## Audit trail

- [coordination.py](coordination.py) reports eligibility and order in `summary.csv`, `motifs.csv` and `controls.csv`. The historical audio part of the earlier project is excluded from this standalone tag replay. The development views are fixed in the control plan. Other tags on those dates stay outside those totals. For each recipe take 1,999 draws with NumPy generator seed 826, in sorted tag order. Compare observed counts to the simulated upper tail with one added to numerator and denominator. For the pace control keep each role’s successive gap with the arriving click count. Intervals can change order only inside a single role and recording block, split at gaps over ten seconds. The label shuffle preserves start times but loses individual pace.
- Within-click check in `motifs.csv` uses the median of at least three valid IPI1–4 entries in [1,10] ms. Each role’s two values must be within 0.15 ms and the three pair medians must differ by more than 0.30 ms. The path margin multiplies the closest adjacent separation by 1,500 m/s. Both are sensitivity checks.
- For March 19, align S01 rows 1342–1346, 1472–1476 and 1492, 1494–1497 in order, counting the header as line 1. Subtract each tag’s median offset relative to sw078c, 2466.8866 s for sw078a and 1242.6157 s for sw078b. These five previously selected triples approximate local clock differences. Travel-time bias and drift remain possible. `receivers.csv` shows the 15 unique source starts on the S01 numbering. `other-tags.csv` compares the overlapping windows on S19A numbering to S01. Do not equate line numbers across versions.
- [missing_voices.py](missing_voices.py) gives all 2,462 removals in `deletions.csv`, the longest runs’ individual and joint cuts in `cuts.csv`, and cross-release checks in `versions.csv`. To invalidate every original six, select the last position in the first remaining interval of five gaps or six roles, then repeat. Moving a selected position to that endpoint cannot miss a later interval it previously covered. `minimum.csv` records the counts.
- [Boundary tests](coordination_check.py) cover all 90 permutations of two of each of three labels, ties, recording boundaries and the observed counts. [Independent check](missing_voices_check.py) recomputes gains and losses with decimal time and explicit six-start scans. It tries every first-interval choice with dynamic programming and inserts literal unknowns at each tested placement. Expect 49 repeats in 17 overlapping clusters and 34 removals that create at least one new repeat. The two calculations check the same data.
