# T-1815 · Prefix-code scores and replay

**Verdict: prefix-free structure fails. Pacific templates are more prefix-rich than permuted controls; Dominica exceeds its decoy median but is tolerance-sensitive. Opposite directions are post hoc leads only.**

## Commands

Python 3.11+ standard library. Keep S02 and S01 outside Git.

```sh
python3 -I experiments/prefix_code.py "$D" --gate
python3 -I experiments/prefix_code.py "$D" > results.txt
```

Input SHA-256:

- `S02/pacific_coda_data.csv`: `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`.
- `S01/DominicaCodas.csv`: `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`.

Plan commit `5e402fbde6` preceded collisions. Scorer commit `1845766d75` followed the coverage-only gate. Final plan-correct coverage: 326 S02 templates on seven clans and 6,983 ordered pairs; 45 S01 templates on two clans and 482 pairs.

## Plan-correct primary output

| Archive | Real collisions / pairs | Real | Decoy median | Decoy p5 | Decoys ≤ real |
|---|---:|---:|---:|---:|---:|
| S02 | 561 / 6,983 | .080337964 | .061721323 | .057568380 | 200/200 |
| S01 | 70 / 482 | .145228216 | .124481328 | .109958506 | 194/200 |

Real rates exceed medians rather than meeting the frozen reduction gate. G1, G2 and G3 fail. Every S02 clan omission has real above, not below, its retained-template decoy p5.

S02 per-clan real rates: FP .052293578, PALI .019975031, PO .069705094, REG .240506329, RI .039355993, SH .050161068, SI .154613466. S01: EC1 .100257069, EC2 .333333333.

The full output prints every collision with clan, type, gap counts and scale, plus all omissions and sensitivity panels.

## Implementation history

1. The initial decoy routine shuffled the template dictionary but `count()` read original gaps stored in the pair list. Every decoy therefore equalled real. That run was invalid. Correcting template lookup changed only the decoy distribution.
2. Independent review then identified plan mismatches: average rather than upper-median scale, silent mixed-length truncation, an excluded two-click type, and full-repertoire rather than retained-template omission decoys. These were corrected. S02 excludes mixed group SI/59; S01 excludes EC1/6-NOISE and EC1/5-NOISE. Two-click types are eligible.
3. The min-10 sensitivity's original wording was imprecise. It uses clan-type median templates from groups with ≥10 calls, not individual calls as templates. This post hoc wording correction enters no gate.

The scorer's first real collision count (733 S02/65 S01) and all preliminary decoy summaries are superseded by the plan-correct values above. No result is selected by favourability.

## Independent check

An independent implementation initially reproduced the scorer and identified the upper-median and coverage mismatches. A final corrected audit then found **zero remaining mismatches**: all 631 real collisions (561 S02 + 70 S01), their clan/types/gap counts/scales, primary and sensitivity decoy distributions, clan rates, retained-only omission decoys, mixed-length exclusions, S01 two-click eligibility, minimum-10 type-median sensitivity, gates and verdict agree. This verifies arithmetic and plan fidelity on the same catalogues, not biological replication.
