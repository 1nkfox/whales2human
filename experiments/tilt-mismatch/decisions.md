# T-1329 · Decisions in order

1. [Plan at 8864d3d](https://github.com/SeiOkami/whales2human/blob/8864d3d847e1adfc806a87d22db69e158be75332/experiments/tilt-mismatch/plan.md).
   No reserved encounters. I inspected the previously reported outcomes,
   reader and source metadata and counted possible references before the plan.
   [Draft #1329](https://github.com/DenisSergeevitch/whales2human/pull/1329)
   opened with that commit only.
2. [Code at 6a1e0594a](https://github.com/SeiOkami/whales2human/commit/6a1e0594a).
   Development gave 75 scores on six dates. All four dates with ≥5 cases
   got worse. C → C+M squared error .150897 → .159625, saving −.008728
   (delete-date SE .009066), versus 903/999 rotations at least as good.
   The coefficient was positive but the forecast failed. Of 1,575 incoming
   labels, 955 lacked the required reference, 6 failed prefix rules,
   467 failed overlap checks, 7 lacked history and 65 lost to spacing or
   reference reuse. Three unique alternate-tag links on two dates favored
   M in the aggregate on each. These links reuse the test timings and
   fall on dates with disputed roles. They cannot rescue the prediction.
3. Freeze unchanged for the five later dates. The development failure
   stands regardless of later performance. Check the support threshold
   even if the later scores look favorable. Verify every pair and forecast
   against an independent reading of the source. Inspect the mismatch
   between declared and reconstructible click counts without changing
   selections.
