# W02: previous dive memory versus opening tempo

**Type:** exploratory reanalysis of the already scored W02 caller sample. These observations cannot provide confirmation or biological replication. Question: does a whale’s immediately preceding completed deep excursion predict its next 20-minute stay as well as the W02 first-five-click forecast?

**Closest work.** W02 (`discoveries/dive.md`; 42/45 opening decisions, 43/45 pre-coda descent) reports movement as the stronger rival. T-1376 found neighbouring hunt length was not significant at its planned threshold (p=.0524); T-1567 found length persistence on Gulf of California tags. #1721 studies a different outcome: a shallow exit within one minute after a deep-dive cycle. The observation that would separate the accounts is whether the prior dive’s duration, measured before the current coda, predicts the current ≥20-minute stay on the same opportunities and beats the frozen tempo rule and descent rule.

## Cohort, clock and history

Start with all 45 fixed rows of `experiments/dive-events.csv` at base `9b36b8795455466e849256a180491bbad66f1998`. Join each `dialogue_row` (CSV header is row 1) to S01 `TsTo`, `ICI1`–`ICI4`; fifth-click time is `TsTo + sum(ICI1..4)`. Join tag to the same-date S06 v2 pressure file. Use the W02 10 Hz clock and depth transformation in `experiments/dive.py`: replace raw p[0] with p[1], trailing five-sample median, shift as in that script, and set the first four smoothed values missing. A shallow visit starts at the first sample of 50 consecutive samples at ≤10 m. For a scored coda require its fifth-click sample to be >10 m and the manifest’s 1,205 s follow-up coverage. A preceding complete excursion is available only if two distinct shallow-visit starts occur before that fifth click. Retain those 41 rows; exclude exactly four with no prior bounds (S01 rows 3130, 3306, 56 and 1553). Missing pressure, malformed/nonfinite values, or absence of a prior dive departure between the two visits abstain and are listed before scoring.

For the **previous-dive forecast**, take the last two shallow-visit starts before click five, v0 and v1. The previous dive starts at the first sample >10 m after the five-second shallow interval at v0 and ends at v1. Its duration is (v1 − departure)/10 s. Predict `away` if this completed duration is ≥1,200 s; otherwise predict `back`. This is a fixed carry-forward rule, not a fitted model. The rule’s surface-time/phase mismatch with W02’s click-five outcome is a known limitation.

## Predictions, score and failure

Use the already fixed outcome: `away` iff no shallow-visit start occurs in the 1,200 s after click five. On the same 41 cases, compare three fixed forecasts: (1) previous-dive rule above; (2) W02 opening span <500 ms predicts away; (3) W02 pre-coda descent ≥0.9 m/s predicts away, with speed from smoothed depth change between 6 and 1 s before click one. Primary score is forecast accuracy; report counts, every miss, and equal-date mean accuracy for all seven recording dates. Primary contrast is opening minus prior-dive accuracy. Compute an exact two-sided sign-flip over all 2^7 date-level accuracy differences, retaining zero-difference dates. Report movement identically as the strongest known rival. Leave out each date in turn; separately omit 31 March because two pairs of tag trips were previously identified as shared descents. A result is **sound-favoring** only if the primary date-weighted contrast is positive, its two-sided date sign-flip p≤.05, and its sign remains positive after omitting any one date; **memory-favoring** is the symmetric rule. Otherwise call the contrast inconclusive. No threshold search or resubstitution.

The unit is an eligible tagged excursion. Tags on a date, repeated whales across dates, and the known shared March 31 descents are dependent; date-level sign flips and the March 31 deletion are descriptive guards, not population inference. Strongest remaining rivals are the pre-coda movement rule, repeated dive state, shared social/foraging context, and uncertain caller identity. Prior data and W02 outcomes have been inspected, so every result is exploratory. Do not claim signaling, causality, independent transfer or translation.

## Inputs, terms and replay

S01 `sperm-whale-dialogues.csv` SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2` (dialogue rows, call times and gaps; credit Sharma et al./Project CETI/DSWP, source terms as in SOURCES.md; no rows redistributed). Derived W02 manifest SHA-256 `12b3e74147c3ee497712ee967bd9b88346ae4936aa61e3519be10cac7efb1429`. S06 v2 pressure files, Jacobs et al., CC BY 4.0; no sensor rows redistributed:

```
22565bea4ff573ea949fd30f37bd0ce32a242f5a995c503c2feaa39929d7460c  sw14_106aprh10.mat
88b6b45e4ea385677e16b4f85fd9c6f33e454b238437f91028de92d14ac9d8ae  sw14_106bprh10.mat
f0a42b091984a804904e307dec6a76041d9007ec9c511731f23d9bd554a1fee6  sw14_114bprh10.mat
1b7cfcc18195c63bcd6e800f76269859ed84606be88e7f3a7a2a66c3b5648f48  sw14_119aprh10.mat
782295a97a144402a26f8b107704b21247c3b68ade1e96912a7e33f5c5942c4e  sw14_119bprh10.mat
3d3e087e4a81676b1d643f9f92687da0fd6879458521642f6cadafb7111f8861  sw15_061bprh10.mat
d5ddb1935a153bfd8e9d95d2ba59e22f3a9465989e3c7f15a3b68f5ace7a011c  sw15_078aprh10.mat
d72d1eebd2433a8ec2594ce3c06d864895f837611302fbe4b8da32d82c13d2ef  sw15_078bprh10.mat
88f7fb43f9a8c70a68f669f66cdd297755e5afd86631bfeb2da7005da54e9704  sw15_078cprh10.mat
4eb203ba4c8e54d6a8531677f4bcaae9f7388c2899bfa65f1e012993b87491bc  sw15_085aprh10.mat
3ea8e4faaeaba078b3497b354ee3f0212bd42bd3a08940d435ce816a0d1ec371  sw15_090aprh10.mat
277e832d6a0729ed0b7a0fae3a1127c0dbfc4d0a2aebe724612671b1613c7ff8  sw15_090bprh10.mat
```
All 12 S06 hashes and the S01 digest were independently matched to the staged bytes before this plan. Planned replay after the scoring program is written: `python -I experiments/w02_cycle_memory.py "$D/S01/sperm-whale-dialogues.csv" "$D/S06"` and independent `python -I experiments/w02_cycle_memory_check.py "$D/S01/sperm-whale-dialogues.csv" "$D/S06"`. The first must list the 41 eligibility rows, all forecasts/misses, date differences and deletion sensitivities; the second rebuilds prior-cycle boundaries from raw pressure and checks all decisive counts without importing the scorer.
