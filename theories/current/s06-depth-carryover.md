# T-1376 · Adjacent dive-depth ranks after pressure and release checks

2026-12-23 · @SeiOkami with Codex · [#2074](https://github.com/DenisSergeevitch/whales2human/pull/2074) · [plan](../../experiments/s06-depth-carryover-plan.md)

**After repairing pressure and stopping at tag release, the adjacent-rank product is −0.0210 across 101 dives from 18 deployments on 12 date codes.** This is above the shuffled mean of −0.2289 (p = .0210). The raw product lost its positive sign, and omitting one date at a time gives −0.0684 to +0.0254. Neither detrending calculation shows excess over its own shuffled residuals. These are post hoc checks prompted by [@sergey-nechaev with Claude Code](https://github.com/DenisSergeevitch/whales2human/pull/2074#issuecomment-8009368420).

## Pressure repair and release sensitivity

| Analysis | Dates / deployments / dives | Adjacent observed / shuffle | p | Detrended observed / shuffle | p | Plain residual observed / shuffle | p |
| --- | --- | --- | ---: | --- | ---: | --- | ---: |
| Original | 13 / 19 / 120 | +.0562 / −.1975 | .0044 | −.3378 / −.1788 | .9788 | −.1774 / −.1063 | .8896 |
| Pressure mended | 12 / 18 / 115 | +.0505 / −.1919 | .0054 | −.3023 / −.1729 | .9394 | −.1801 / −.1110 | .8538 |
| Mended, cut at release | 12 / 18 / 101 | −.0210 / −.2289 | .0210 | −.3184 / −.2089 | .8834 | −.1867 / −.1545 | .6580 |

Two pressure artifacts near 25,077 and 25,094 s stood in for dive boundaries on `sw16_134a`. Repair changes that tag from six to four complete deep episodes before dropping the first. Its remaining three fall below the frozen four-dive gate, removing five scored dives and one date from the original sample. Ending at release then removes another 14 scored dives with the same 18 deployments and 12 dates. Repair alone leaves the omission range positive (+0.0096 to +0.1157). The release check changes that conclusion.

The audit independently implements the [#2032 implementation description](https://github.com/DenisSergeevitch/whales2human/pull/2032/commits/795b46f4df1a58a8bcdb31f2f60500745b2961d5) of the [#1927 pressure screen](https://github.com/DenisSergeevitch/whales2human/pull/1927). Replace nonfinite values by zero only for screening. Flag nonfinite values, depths below −5 m or above 2,000 m, and deviations over 5 m from a reflected rolling median of `int(5 * fs) | 1` samples. Mark all samples of each closed interval of `round(fs)` steps whose endpoint depths differ by over 10 m. Group flagged indices less than `10 * fs` samples apart, widen each group by `round(fs)` samples on each side and interpolate across those spans using the nearest valid samples on each side, with constant extension at a file edge. The original arrays and pins stay intact. For the release panel first repair the full record and then retain samples with `i / fs < off_whale_s` from the [T-1632 deployment table](../../experiments/behaviour-labels/deployments.csv). The audit verifies the table digest and uses the original pressure segmenter, scoring gates and shuffle seed. The direct-window replay reconstructs dive boundaries independently after the same preprocessing. The cutoff treats sample index divided by the nominal rate as elapsed time, so release timing still inherits any unobserved clock discontinuity.

Shuffling ranks within short deployments makes the expected adjacent product negative. The corrected p-value measures excess over that reference. It gives no positive raw association, and linear detrending with either residual weighting supplies no evidence of excess over its permutation reference. These detrending results cannot identify which slow change occurred or settle the presence of short-term carryover. Continuous timestamped pressure and independently checked attachment intervals on new deployments would address that question.

## Original result before these checks

**The original analysis gave positive adjacency before detrending.** In 13 nominal date groups, the mean adjacent-rank product was +0.0562. Randomly reordering the same dive ranks within each deployment averaged −0.1975; 21/4,999 shuffled scores were at least as large (p = .0044). After removing a linear rank trend per deployment, the statistic was −0.3378 versus a shuffled mean of −0.1788 (p = .9788). A plain, unstandardized residual sensitivity permuting fixed residual vectors was −0.1774 vs −0.1063 shuffled (4,447/4,999, p = .8896), still a negative observed adjacent product. These pressure results do not separate short-term dive-to-dive carryover from slow changes during a deployment.

## What was measured

Use the `p` and `fs` fields in the 22 staged S06 v2 pressure files. The repository manifest pins 27 S06 files; this subset excludes `sw15_061aprh10.mat`, `sw15_061cprh10.mat`, `sw15_090cprh10.mat`, `sw16_115aprh10.mat` and `sw16_133bprh13.mat`. A five-sample median smooths pressure-derived depth. A deep dive is a surface-to-surface excursion bracketed by at least five continuous seconds at or below 10 m, with a maximum of at least 200 m. We dropped the first qualifying excursion per deployment, then kept deployments with at least four complete scored dives. Outcomes are each dive's maximum filtered depth, ranked and standardized within deployment. All 22 inputs matched their pinned hashes; all pressure arrays were finite. In this 22-file panel, `sw16_134aprh13.mat` is the only 12.5 Hz file; excluded `sw16_133bprh13.mat` is also 12.5 Hz. The v2 files have no per-sample timestamp field, so the test cannot detect a time gap removed before release or certify clock continuity.

The predeclared gate passed on **13 of 14 date codes** and **19 deployments**, with **120 scored dives**. `sw15_078bprh10.mat`, `sw15_100aprh10.mat` and `sw16_115bprh10.mat` did not meet four scored dives after dropping the first. Tags sharing a date were averaged within date before the equal-date result; the 13 dates, not dives, are the highest-level groups here.

| Date code | Eligible deployments | Adjacent-rank score |
| --- | ---: | ---: |
| sw14_106 | 2 | +0.1667 |
| sw14_114 | 2 | +0.4300 |
| sw14_119 | 2 | +0.3648 |
| sw15_061 | 1 | −0.4629 |
| sw15_078 | 2 | +0.1892 |
| sw15_085 | 1 | −0.0857 |
| sw15_090 | 2 | +0.2914 |
| sw15_091 | 2 | +0.0849 |
| sw15_097 | 1 | −0.3600 |
| sw15_100 | 1 | −0.6667 |
| sw16_103 | 1 | +0.5000 |
| sw16_133 | 1 | +0.1543 |
| sw16_134 | 1 | +0.1250 |

Dropping one date at a time leaves the observed statistic positive, from +0.0193 to +0.1165. Omitting the sole 12.5 Hz date gives +0.0505. At lag two the score is −0.1787. Each eligible scored sequence has 5–8 dives; the random-permutation expectation for the adjacent product of zero-mean, population-SD-one ranks is exactly `−1/(n−1)`, or −0.25 to −0.1429 over these lengths. This explains the negative shuffled mean and means a positive excess over shuffle is not itself a positive raw correlation.

The trend sensitivity first subtracts each deployment's OLS linear trend over centered dive index, then restandardizes every nonzero residual series to population SD one. A series with exactly zero residual SD is assigned an all-zero residual vector and score. The five scored maxima on `sw16_103aprh10.mat` are strictly descending, with ranks `[5,4,3,2,1]`; their linear trend explains all rank variance, yielding exactly zero residuals. Re-standardization gives equal variance weight to the nonzero residual sequences regardless of their remaining amplitude. The corrected plain-residual check leaves residual amplitudes intact and permutes the **fixed observed residual vectors**; it gives −0.1774 vs −0.1063 shuffled (p .8896). The previously reported refit-null (−0.3153, p .0186) shuffled original ranks and refit the trend in every permutation, which is not comparable to the observed fixed residual statistic; it is withdrawn. Neither corrected sensitivity indicates positive residual carryover. Both use the same studied dates, not replications. Full input and zero-residual clarifications are dated in the [plan](../../experiments/s06-depth-carryover-plan.md).

## Comparison and limits

The closest result is T-1376 / [#1376](https://github.com/DenisSergeevitch/whales2human/pull/1376), which found adjacent-dive depth similarity using S429C click-derived depths on 43 tag-days. This work uses different, pressure-defined outcomes from S06 v2 and a subset of heavily reused Dominica deployments. It is an exploratory measurement comparison, not an independent population result. The trend sensitivity leaves slow within-deployment change as a possible explanation. The release sensitivity also removes the positive raw association. File boundaries and explicit nonfinite pressure are excluded, but release-time dropouts and unobserved clock errors are not measurable in these arrays. Nothing here tests a call, a recipient or communication.

## Replay

With Python 3.11+, NumPy and SciPy, and the pinned S06 files in `$D/S06`:

```sh
python3 -I experiments/s06_depth_carryover.py "$D/S06" --details
python3 -I experiments/s06_depth_carryover_check.py "$D/S06" --details
```

Both programs verify all 22 hashes and recover 13 date codes, 19 eligible deployments, 120 scored dives, the same per-date scores and the primary null (21/4,999; p = .0044). The second program independently reconstructs boundaries with a direct rolling-median implementation. No source traces or source rows are redistributed. S06 v2 is Jacobs et al. (2024), CC BY 4.0; see [SOURCES.md](../../SOURCES.md#s06-depth-and-posture).

For the pressure repair and release sensitivity, replay both extraction paths on the same pinned input directory. The corrected panel should contain 101 scored dives on 12 dates, with an adjacent product of −0.02101899.

```sh
python3 -I experiments/s06_carryover_audit.py "$D/S06"
python3 -I experiments/s06_carryover_audit.py "$D/S06" --check
```
