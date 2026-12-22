# T-1792 · Click attraction transfer results

**Verdict: inconclusive; the S19A attraction lead did not transfer to May 2018.** The fixed signed model lost to its own-rhythm baseline and the overall sign was opposite attraction. Only 14 near opportunities remained, against the frozen coverage requirement of 30 with at least 10 on each date. This is not a powered refutation and not a partial confirmation.

## Reproduce

Python 3.11+ and xlrd 2.0.2. Keep the pinned S01, S19A and 27 S04 sources outside the checkout. The scorer checks every input against `experiments/inputs.sha256` and `experiments/click-avoid.sha256`.

```sh
python3.11 -I experiments/click_attraction.py "$D" --gate
python3.11 -I experiments/click_attraction.py "$D" --details
```

Plan commit: `3b155ff2e7`, before any T-451-model May outcome. Scorer commit: `c8e6337061`, after the coverage-only gate and before the full score.

## Frozen training

T-451 retained 4,116 S19A opportunities. The predeclared quality rule removed 13 shared-click and 50 microsecond-gap cases, leaving 4,053. The all-date raw `x` coefficient was **−6.611815654 ms per unit**, so the frozen model predicts attraction. Both models and their training standardisation were then left unchanged.

## May coverage

Of 27 first worksheets, 243 rows lacked roles; 84 and 32 rows came from the previously disputed sw140b_Coda_27 and sw143a_Coda_8. The remaining 311 rows supplied 678 opportunities. No May case was removed by the fixed quality rule.

| Date | Retained opportunities | Near | Near wearer codas |
|---|---:|---:|---:|
| 2018-05-20 | 319 | 11 | 9 |
| 2018-05-23 | 359 | 3 | 3 |
| **Total** | **678** | **14** | **12** |

Coverage fails: 14 < 30 total and 3 < 10 on 23 May.

## Primary result

Sign contrast is mean outcome for `x < 0` minus mean outcome for `x > 0`; attraction requires positive values. Squared errors average within each date and then equally across dates.

| Measure | Overall | 20 May | 23 May |
|---|---:|---:|---:|
| Sign contrast, ms | **−1.643772** | +4.889911 | −17.164517 |
| M0 squared error | **394.420208** | 497.601679 | 291.238736 |
| M1 squared error | **394.914899** | 497.701946 | 292.127851 |
| M0 − M1 gain | **−0.494691** | −0.100267 | −0.889115 |

Fixed-M0 alignment `S = +12.983549`; coda-level attraction tail **p = .63654** over 10,000 sign flips. All of G1–G4 fail. With the common local-pace adjustment, M0/M1 squared errors were 4994.634166/4995.021331, so the signed cue still lost. This control increased errors for both forecasts and is reported without using it to explain away the primary result.

The uncleaned sample is identical (no quality exclusions fired). At W = 15 ms M0/M1 were 394.465768/394.517957; at W = 40 ms, 394.379359/395.385483. The five near steady-rhythm cases gave 338.524531/340.747759. Removing masking-prone outcomes changed nothing. None supports attraction.

## Independent arithmetic

A second implementation reconstructed the S19A training sample, May worksheets, quality screens, frozen predictions, local-pace control and sign null without importing the transfer scorer. It agreed on every count and all 14 near-case rows (maximum difference from the six-decimal report \(4.98\times10^{-7}\)). Its independent values were training raw `x` −6.611815654288, overall sign −1.643772083 ms, M0/M1 394.420207545/394.914898762, gains −0.100267480 and −0.889114955, and attraction p .63653635. The local-pace implementation matched the frozen rule and all 383 shifted cases. This verifies arithmetic on the same annotations, not biological replication.

## Interpretation

T-22's simple May comparison had toward at 27.04 ms versus keep at 28.71 ms on 12 scores, but its local-pace estimate erased that benefit. The present result is consistent with that warning: a different selection and a learned signed model do not reproduce a useful attraction adjustment. It cannot distinguish attraction too small to detect here, annotation blending, or no attraction.

No caller identity, direct sound path, hearing or intentional synchronisation is established. The next useful test is T-451's existing requirement: at least 500 independently assigned near collisions from five or more wearers, with shared clicks excluded and no recorder supplying more than a third. Attraction must be frozen before those outcomes are scored.
