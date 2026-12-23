# T-373 · Dive-cycle phase within baseline episodes

**The partner-phase forecast did not improve within continuous baseline episodes.** On the seven reused dates, the episode-core contained 106 ordered-pair cases from 78 distinct recipient cycles. Equal-date skill was −0.110; only two of four dates with at least eight cycles improved. The observed value was below the 95th percentile of 199 phase rotations within the same baseline episodes (−0.068; add-one fraction 0.165). This does not establish that whales never adjust their dive timing.

The [frozen plan](../experiments/dive-phase-session-plan.md) applies the original [T-373](../theories/current/dive-phase.md) case rule and then requires B's cycle and own-clock history, and A's reference and period history, to remain in one supplied baseline episode per tag. S148M episodes use the released `Session` labels. S160W episodes use contiguous `fitBool_baseline` runs and are not claimed as session IDs. Each distinct B cycle receives total weight one across its retained caller comparisons. The scoring unit is deployment date.

The original 137 eligible ordered-pair cases (106 distinct B cycles) reduce to 106 core cases (78 cycles); 31 cases cross an episode in B, A, or both. Core per-date skills were +0.0104 (2005-07-18), −0.5298 (2017-07-01), −0.7720 (2017-07-05), −0.0867 (2019-08-29), +0.1661 (2019-09-12), and +0.0294 (2019-09-16). Four dates met the eight-cycle support floor; two had positive skill, and their supported-date mean was −0.1100. The 95th percentile of the within-episode rotation scores was −0.0675. The independent recount exactly reproduced case, distinct-cycle, exclusion, date-skill and rotation counts and scores.

This is a sensitivity analysis of previously examined recordings. It adds no encounter or independent replication, verifies no sound reception, and does not change the original inconclusive T-373 result. The smaller and clustered sample leaves weak effects unresolved. See [PR #1957](https://github.com/DenisSergeevitch/whales2human/pull/1957).

## Replay

With the pinned S148M and S160W files staged outside the repository as `$D/mtab.Rd` and `$D/Supplementary_data.Rdata`:

```sh
python3 -I experiments/dive_phase_session.py "$D/mtab.Rd" "$D/Supplementary_data.Rdata"
python3 -I experiments/dive_phase_session_check.py "$D/mtab.Rd" "$D/Supplementary_data.Rdata"
```

Both programs verify SHA-256 before parsing. The scorer uses NumPy weighted least squares; the independent recount reconstructs rows and solves the weighted normal equations separately. No source rows are redistributed.
