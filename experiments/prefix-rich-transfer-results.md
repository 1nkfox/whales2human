# T-1815 · Mediterranean prefix-rich transfer

**Verdict: failed transfer.** The opposite direction learned from S02/S01 did not reproduce on S782M.

## Commands

Python 3.11+ standard library. The transfer scorer reuses the corrected T-1815 functions unchanged.

```sh
python3 -I experiments/prefix_rich_transfer.py "$D" --gate
python3 -I experiments/prefix_rich_transfer.py "$D"
```

Input: `S782M/data_MedSpermWhales_AnalysedCodas.csv`, SHA-256 `67148f6eed6d8373755eabe9409941e4fc033d34c365949d3a77897f5ebe2d71`. Only clean rows, dialect/type labels, dates and intervals are used. No source rows are published.

Transfer plan commit `a7f2339e27` preceded S782M collisions. Scorer commit `7e474f4928` followed the coverage-only gate: 56 templates on three dialects and 479 ordered pairs.

## Primary

- Real collisions: **10/479 = .020876827**.
- Decoy median: **.025052192**; 95th percentile **.035490605**.
- Relative excess: **−16.667%**; decoys ≥ real: **150/200 = .750**.
- Coverage passes; G1, G2 and G3 fail; verdict **failed transfer**.

All ten real collisions are printed with dialect, types, lengths and scale. Omissions:

| Omitted dialect | Real | Retained decoy median | p95 | Pass |
|---|---:|---:|---:|---|
| NA | .021459227 | .023605150 | .036480687 | no |
| fast | .006535948 | .026143791 | .045751634 | no |
| slow | .026548673 | .023598820 | .038348083 | no |

Sensitivities: 5% real .004175365 vs median .010438413; 15% real .050104384 vs .041753653 but 44/200 decoys ≥ real; ≥10-call type templates real and median both .034749035. None changes the verdict.

## Independent check

A separate implementation reconstructed the clean S782M templates, all ten collisions and scales, permutations, omissions and sensitivities with **no mismatches**. It confirmed 56 templates, three dialects and 479 pairs; primary real .020876827, median .025052192, p95 .035490605 and tail .750; all omissions and the failed verdict. It also verified upper-median scaling, exclusion of 412 contaminated rows and one nonpositive-interval row. Synthetic fixtures confirmed mixed-group exclusion and clean two-click eligibility, although the real panel contains neither case. This verifies arithmetic and plan fidelity, not biological replication.
