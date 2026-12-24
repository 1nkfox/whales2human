# A consistent alignment choice admits a false offer on clip 216

**Zero broad errors is not guaranteed.** On February 3 query 216 has catalogue label 5561. Against February 1 references 172 and 185 the original marked rule abstains. One consistent assignment across all roles permits distance 0.833311798 samples. Reference 172 lies 0.830274742 samples away and wins as 5560. The other distance is 5.284340671. This is a false outsider issue.

| Historical date | Triples | Original daily median | Witness daily median |
|---|---:|---:|---:|
| Feb 1 |141|0.533192|0.548267|
| Feb 2 |442|0.965999|1.118356|
| Across dates |583|0.749596|0.833312|

Use [these one-based center-set rows](id-audioguardwitness-witness.csv) in markambiguity b5058e110, excluding the header, and the original choice everywhere else. Ten clips change, including reference 172. Query 216 and reference 185 stay fixed. This example does not minimize the number of changes. Direct scalar replay recomputes [daily medians](id-audioguardwitness-medians.csv) and [the decision](id-audioguardwitness-decision.csv).

## Remaining uncertainty

The [search](id-audioguardwitness-search.csv) expanded 301 nodes of 2,048 allowed. All 15 unresolved slots involving 283 are excluded by consistent historical choices. For each partial assignment, every calibration triple takes its maximum distance over still-free clips. Monotonicity passes these upper bounds through both medians. A branch is impossible when its bound falls strictly below the smallest distance yielding an incorrect winner under any test assignment.

Following the [plan](id-audioguardwitness-plan.md), search stopped at the first witness. One slot remains unresolved, 216 against 172 and 196. [Replaying the same assignment](id-audioguardwitness-replay.csv) gives a limit of 0.826531693 there and correctly abstains. Together with audioguardfinebound fd37d50f6 this leaves at most two broad errors and one demonstrated error. These are sensitivity results for tied choices on reused clips. They establish neither error probabilities nor physical identity.

[Code](id_audioguardwitness.py) uses the frozen fractional lags in audioguardfineties 68ad4f13b, audioguardfine 15c7ddea0, audiopeakcut 6153cc080, audiolink 10b8baa60, audioscreen ed615e7cd and local audioindependence metadata.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 ../inputs/adapt-env/bin/python -IB experiments/id_audioguardwitness.py ../inputs ..
```
