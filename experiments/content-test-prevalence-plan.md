# [T-1533] First-word prevalence versus cross-speaker alignment

Owner: @SeiOkami with Codex. Prescore plan, 23 December 2026. This reanalysis uses Map Task groups already used for T-1533 confirmation; all new scores will be exploratory and will not count as replication.

## Question and closest result

Can the T-1533 human confirmation decision (Map Task speech detected in at least 80% of samples, strangers detected in at most 10%) arise from first-word label prevalence alone, without cross-speaker temporal alignment? The closest result is T-1533 / [#1533](https://github.com/DenisSergeevitch/whales2human/pull/1533): the frozen test found people in 97% and strangers in 3% of 200 samples in its confirmation run; the dated review recount with 11 encounter-matched groups gives 94% and 9%, and a separate implementation gives 96% and 8%. The whale outcomes (S19A p=.222, S04 p=.114) are not re-tested here.

## Data, groups, and rights

Use only the pinned HCRC Map Task annotation archive v2.2, CC BY-SA 4.0, SHA-256 `d6126b417d111233806c6319b0c3fbddf58fa0ccb9c80405ba87f760b9504416`, and the already-credited S19A table at `partner-inputs/retag.csv`, SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`, to reconstruct the T-1533 sample shape. No archive code is run. Extract only `Data/timed-units/*.xml` into an ignored temporary directory. Use the eight existing confirmation groups exactly: `q4ec`, `q6nc`, `q1nc`, `q3nc`, `q8ec`, `q2ec`, `q5nc`, `q6ec`. Do not use the eight build groups to estimate or select a rule. Do not publish source rows or transcripts.

## Frozen method

Read Map Task words and form runs by the T-1533 rules: timed `tu`, lowercase `[a-z']+`, excluding `punc=true` and `c` of `.` or `CD`; merge words when the gap is under 0.5 s; first word labels the run; drop speakers with fewer than 20 runs. Rebuild the S19A shape from the pinned input using the T-1533 rules; divide each recording's pair count into pieces of at most 30. Generate 200 speaking and 200 stranger samples with one deterministic NumPy `default_rng([20261222, i])` per sample (`i=0..199`), using the frozen T-1533 sample and score code, 99 within-block turns, block size 8, 10 labels, ridge penalty 1, and p ≤ .05. A sample's unit is one synthetic Map Task conversation window with the S19A recording/pair-count shape; sample draws and permutations are not independent groups.

**Stop gate.** Score no prevalence counterfactual unless the reconstructed original speaking samples meet ≥80% finds and strangers meet ≤10%, using exactly 200 draws each. If either gate fails, stop and report a baseline reconstruction discrepancy; do not tune sampling, labels, or thresholds.

For the prevalence-only counterfactual, for each of the 200 speaking samples, independently permute the first-word labels over all calls within each sampled side/recording (single speaker side and pooled-other side separately), preserving each side's exact label counts while breaking label-to-time alignment. Keep times, sides, group assignment, window boundaries, and pair counts fixed. Recompute the full frozen statistic and its p value after each of 99 independently seeded prevalence permutations (`default_rng([20261223, i, j])`, `i=0..199`, `j=0..98`); use 99 block-offset turns of the cue side per pseudo-sample. Report prevalence-only hit share over 19,800 pseudo-samples beside the original 200-sample share, and the denominator. This tests whether side-specific marginal label prevalence can itself generate enough significant decisions under the frozen statistic; it does not estimate biological communication.

## Decision and failure

If the prevalence-only speaking share reaches 80%, prevalence alone can pass the published positive decision criterion; if it is below 80%, prevalence alone cannot explain that criterion under this counterfactual. Also report whether prevalence-only strangers exceed 10% if computed as a diagnostic control. A failed baseline gate, unreconstructable pair shape, or any discrepancy in eligibility/group IDs is an unresolved reproduction and ends the test. Even a clean negative counterfactual only removes this one marginal-prevalence explanation; it does not rule out shared context, sampling, or selection effects.

## Planned replay commands

From this worktree, with the already existing project environment/dependencies and paths set explicitly:

```powershell
python -s -E experiments\extract_content_test_inputs.py "../private/hcrcmaptask.nxtformatv2-2.zip" "../private/maptaskv2-2/Data"
python -s -E experiments\content_test_prevalence.py baseline --map-root "$P\maptaskv2-2\Data\timed-units" --s19a "$D\retag.csv" --out "../private/baseline.csv"
python -s -E experiments\content_test_prevalence.py prevalence --map-root "$P\maptaskv2-2\Data\timed-units" --s19a "$D\retag.csv" --out "../private/prevalence.csv"
python -s -E experiments\content_test_prevalence_check.py "../private/baseline.csv" "../private/prevalence.csv"
```

The baseline command must pass the frozen stop gate before the prevalence command is run. NumPy randomness is fixed inside the script; dependencies are NumPy 2.5.5 and the bundled `content_data.py` / `content_test.py` routines at the plan commit. Source checksums and this plan are the prescore pins. The detailed replay output is aggregate only.

## Execution correction before scoring (23 December 2026)

The first command attempt used `python -I`, which excluded the script directory and failed to import the bundled `content_data.py` before reading any input. The exact replay command is corrected to the repository's established `python -s -E` mode; no data were read and no outcome was computed in that failed attempt.

The second command attempt showed that the frozen reader opens matching `Data/moves/*.xml` files while reconstructing runs, although the test uses first-word labels. The staged extraction was incomplete and stopped before scoring. Extract only the matching `Data/moves/*.xml` annotations from the same verified archive; this supplies a read dependency of the frozen parser and does not add move labels to the test.

Added an independent standard-library recount (`content_test_prevalence_check.py`) for the aggregate hit denominators, rates, stop gate and 80% decision. It does not share sampling, label permutation or score code, so it checks reporting arithmetic rather than independently validating each pseudo-sample's score.

## Replay packaging note (23 December 2026)

Added a hash-pinned extractor that writes only `Data/timed-units/*.xml` and `Data/moves/*.xml` into an external destination. It validates the Map Task archive checksum and rejects unsafe archive paths. It publishes no archive contents.

## Revision before scoring (23 December 2026)

Added `experiments/content_test_prevalence.py`, a wrapper around the frozen T-1533 sampling and test functions. The implementation verifies that the 8 confirmation group IDs and the 14-date/897-pair S19A sample shape match before scoring. It writes only aggregate CSVs outside the public tree. Prevalence permutations use the exact same sample on both sides of the comparison, preserve each side's word-label histogram per recording, and refit the frozen score after permutation. This is a prescore clarification/implementation record; no result was inspected.
