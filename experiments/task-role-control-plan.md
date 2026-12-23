# [T-1533] Does the Map Task positive control depend on role direction?

Owner: @SeiOkami, with Codex. This is a pre-score plan for a reanalysis of already-scored human controls. It is exploratory and does not use new whale outcomes.

## Question and closest result

The frozen T-1533 content test found Map Task talkers in 97% of 200 confirmation samples of 897 pairs, and strangers in 3%. T-1533 notes that a shared task can produce structured dependence even when nobody answers the other. Does the positive-control sensitivity concentrate in one of the task's two speaker-role directions? A strong asymmetry would show that the Map Task hit rate depends on the task's asymmetric instruction and route-following structure. It would limit the control's use as evidence about generic reciprocal dialogue. This asks about pairwise response dependence conditional on role; it is not a permutation of first-word prevalence.

## Data, overlap, and roles

Use only the eight Map Task groups held out by T-1533: `q4ec`, `q6nc`, `q1nc`, `q3nc`, `q8ec`, `q2ec`, `q5nc`, and `q6ec`, with the same 64 conversations and the same group split. These groups and all their conversations were already used in the T-1533 human confirmation, so every result here is exploratory and no group is independent of that positive control. The source is HCRC Map Task NXT annotation archive v2.2, SHA-256 `d6126b417d111233806c6319b0c3fbddf58fa0ccb9c80405ba87f760b9504416`, licensed CC BY-SA 4.0. Keep the archive outside Git and publish no transcript words, rows, or excerpts.

The source filename suffix defines `g` and `f` speakers. Target direction is the target speaker B: `g→f` means a `g` run is the last intervening cue and the next eligible target run is `f`; `f→g` is the reverse. Keep the two directions separate. Read only timed-unit elements with numeric start and end, end ≥ start, a nonempty lower-case `[a-z']` form, `punc` other than `true`, and `c` other than `.` or `CD`, matching T-1533. A run is consecutive words by one speaker joined when the next word begins less than 0.5 s after the prior word ends. Retain speakers with at least 20 runs. A pair requires a target run after the target's previous run by 0–30 s and at least one cue-side run ending strictly after that previous target end and no later than the new target start; use the last such cue-side run. Sort runs by end time before pairing, as in the T-1533 window sampler.

## Frozen matched comparison

Make the same 200 Map Task samples as T-1533's `map2` confirmation: use the exact 14-date S19A shape (897 total pairs, each recording segment at most 30 pairs), the same held-out group pool ordered by SHA-256 of `content-test` concatenated with group ID, and the same source/window sampler. Use `numpy.random.default_rng([20261222, i])` for sample indices `i=0..199`. Do not tune the symbol, model, or null to these outcomes. For every sample, derive the eligible cue-target events and count each role direction. Set `m` to the smaller direction count. With `numpy.random.default_rng([20261223, i])`, select exactly `m` events without replacement from each direction after sorting by group, conversation, and target time; ties use source filename then target run index. Require `m ≥ 250` and at least six of the eight held-out groups to contribute events in both directions. At least 180 of 200 samples must pass these coverage gates; otherwise the result is inconclusive.

For each matched direction separately, apply T-1533's frozen statistic unchanged: first word as label; nine most common labels plus `other`; ridge penalty 1; same last-two-target, previously-heard cue, pause, date and side predictors; same removal of copy and target-habit directions; same sum-of-squares score; circular cue-label turns within blocks of eight source-side calls; 99 null turns; and `p=(1+number of null scores at least the observed score)/100`. Derive the ten-symbol map from all runs in the sampled windows before the directional split, using T-1533's sample order, A/B order and `Counter.most_common(9)` tie handling. The direction-specific fit and table use only the matched events in that direction, while null turns use the original full source-side call blocks. Use a new `numpy.random.default_rng([20261224, i, d])` for each sample and direction, with `d=0` for `g→f` and `d=1` for `f→g`. A sample is a directional hit when its p-value is at most 0.05.

Report the hit shares `H(g→f)` and `H(f→g)` among coverage-passing samples, their signed and absolute difference in percentage points, and all 200 sample pair counts. Also repeat the complete summary eight times, leaving out one held-out group at a time. For each leave-one-group-out run, regenerate the 200 samples with the same 14-date shape, remaining seven groups in the same hash order, and the same sample and match seeds above. Set turn seeds to `numpy.random.default_rng([20261224, i, 2 + excluded_group_index, d])`, with excluded-group indices `0..7` in full hash order and direction index `d=0` for `g→f`, `d=1` for `f→g`. Treat repeated samples as Monte Carlo descriptions, not independent observations; the participant group is the uncertainty unit. Do not claim a population p-value from 200 samples.

## Interpretation fixed in advance

Evidence of strong role-direction dependence requires at least 180 eligible samples, an absolute full-sample hit-rate difference of at least 30 percentage points, and a same-signed difference in at least six of eight leave-one-group-out summaries, with median leave-one-out absolute difference at least 20 points. The higher direction and all group exclusions will be shown. This supports a task-role qualification of the positive control; it does not establish that task structure caused the asymmetry.

If both directions have hit rates at least 60% and differ by less than 20 points, report that the positive-control sensitivity appears robust to this role-direction check. Every other outcome is inconclusive about direction dependence. Failure of the coverage gate is also inconclusive. No outcome permits a new whale claim, a claim of generic language-like reciprocity, or biological replication.

The matched rival is the T-1533 within-source block-shift null applied separately by direction. It preserves each speaker's first-word sequence, timing, role and sampled task conversation while disrupting local cue-to-target alignment. A direction gap is consistent with task-structured role asymmetry, but the annotations do not measure route-progress state independently; this design cannot distinguish task progression from any other role-specific conversational process. The source's move labels are excluded because T-1533 identifies them as a context-informed ceiling.

## Reproduction

After the plan is reviewed, implement the smallest scorer and independent recount. The exact replay command will be:

```sh
python3 -I experiments/task_role_control.py --archive "$P/hcrcmaptask.nxtformatv2-2.zip" --samples 200 --turns 99
python3 -I experiments/task_role_control_check.py --archive "$P/hcrcmaptask.nxtformatv2-2.zip" --samples 200 --turns 99
```

Both commands must verify the archive SHA-256 before reading annotations. The checker will independently extract run times and role direction from the archive; it must reproduce eligible counts, matched sample sizes, hit shares, and the eight leave-one-group-out summaries. Do not score or execute these replay commands until the coordinator verifies the Draft PR for this plan.
