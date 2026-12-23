# Plan — [T-1090] Do the apparent delayed distant-group responses survive one-to-one matching?

Owner: @SeiOkami with Codex · 23 December 2026. This is an exploratory dependence audit of already-scored observations, not new evidence or biological replication.

## Question and rivals

T-1090 counted every ordered pair of group-coda starts in each lag bin. In legs 1–4, C had 12 starts 8–10 s after D starts against a within-leg shift mean of 3.9; this was the largest cell of 240, with family-wise p=0.081. Could that peak be a combinatorial consequence of several calls in one crossing of bouts, rather than multiple distinct response opportunities? A response opportunity must use each D onset and C onset at most once. The rival is interlocking call bouts / common group state, which can create many all-pairs edges from few events. Even a surviving association cannot show hearing or causation.

## Data, provenance, prior use

Use only the already-published S08 NOAA/PIFSC HICEAS 2017 derived files: `experiments/far-groups-codas.csv` (SHA-256 `826b24fde0244b9e4bc4c07f80227a5f502defa029cb77f2ea3e5c84cc825d60`), `far-groups-clicks.csv` (`daa20e10f06c6e0fc18a4d2767b7992ccfe92fd93da5bd8c390f18fc8f444f39`) and S1090S ship table `far-groups-ship.csv` (`627dfbb7cc9331e2b87bb829695e22eb243692e3d337b3a516f1442ec523fb7`). Reuse the exact row screens, group bearing ranges, legs, and fixed-point time correction in `experiments/far-groups-plan.md`; no extra records or downloaded inputs. Groups A/C/D; two leg periods 1–4 and 5a–5c; 19 July 2017 is the sole encounter. All outcomes were already viewed in T-1090. T-1437 reused these codas as a far-group control; T-1475 reuses the same 64 audio minutes, coda/ship tables and A/C/D group pairs. This is an audit only. Follow S08 attribution/reuse guidance and SAMOS credit in SOURCES.md; publish aggregate counts only, no audio or source rows.

## Frozen units and calculations

The primary event unit is a unique cross-group onset pair within a leg-period and lag cell. Keep T-1090’s 20 lag bins with edges `[0.15,2,4,...,40]` s (lower included, upper excluded), all six ordered group pairs, and both leg periods, yielding 240 cells. For each cell calculate (1) original all-pairs count and (2) maximum-cardinality bipartite matching between the two groups’ onsets, allowing every onset at most one match within that cell. Sort onset times ascending; run augmenting-path matching in earlier-onset order and visit admissible later onsets ascending, so ties resolve deterministically. Do not reuse a matched onset within its cell. Matching is recomputed independently for each cell.

To identify dependence without a selected extra bout-gap cutoff, define an episode within a period and unordered group pair as a connected component of the bipartite graph of all starts from those two groups, with an edge when absolute fixed-point onset difference is in `[0.15,40)` s. Report components and how many matched edges in the selected C-after-D 8–10 s cell each contains; do not treat components as independent trials.

## Null, decision and verification

Use 10,000 within-leg shifts, NumPy `default_rng(20261223)`, preserving each group’s call train and shifting it as a block by an independent uniform 20–60 s in either direction, exactly as `far_groups.py` does. For each shifted data set calculate the same all-pair and matching counts over all 240 cells. For each method/cell standardize against its own shift mean and SD, with SD floored at 0.5; the selection-aware statistic is the largest standardized score over all 240 cells. Report the 8–10 s selected cell descriptively, the full 240-cell max-null p `(1 + null maxima >= observed maximum)/(10001)`, and leave-one-period out counts. Also give the count of distinct components containing matched edges in that cell.

**Adverse verdict:** the independent-response-opportunity reading is rejected if matching does not exceed the 95th percentile of the max-over-240 shift null, or if all matched C-after-D 8–10 s edges occur in one component. It survives this narrow dependence audit only if the matching maximum is exceptional and matched edges occupy at least two components. Either way, one encounter cannot establish listener response.

After the plan commit, implement the replay as `python -I experiments/far_groups_one_to_one.py` and an independent checker as `python -I experiments/far_groups_one_to_one_check.py`; both must verify the three input hashes before use and print all 240 observed counts, matching counts, null summaries, episode counts, miss lists and the verdict. Before evaluation, report that 19 July is consumed and freeze code. For the audit, T-1090’s already-published p=.081 and count 12 versus 3.9 are known exploratory values; do not call any result a replication.
