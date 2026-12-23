# T-548 · The joining excess survives a one-onset-per-event cap

@SeiOkami with Codex · [#2057](https://github.com/DenisSergeevitch/whales2human/pull/2057) · [frozen plan](../../experiments/join-cycle-opportunity-cap-plan.md), commit `557aba148286369808552708a4f7f0ee087164b6` · [scorer](../../experiments/join_cycle_opportunity_cap.py) · [independent matching check](../../experiments/join_cycle_opportunity_cap_check.py)

This is an exploratory reanalysis of the same S19A and S01 observations as [T-548](join-cycle.md), not a new encounter or replication. T-548 already limited each recipient silence interval to its next same-voice coda, so each interval contributes at most one event. It also recorded binary cue exposure: multiple wearer onsets in the event's preceding second still counted once. The remaining repeated-opportunity concern was that one wearer-onset row could be credited to starts by multiple other voices.

## One cue row, one event

For each of T-548's 1,617 event endpoints, link every unflagged wearer-onset row in the original `(t−1 s, t]` window. A deterministic maximum-cardinality bipartite match allows each cue row to support at most one event and each event to use at most one cue. The same calculation is applied to each of the original 499 seeded within-cluster rotations. All event endpoints, interval durations, censoring, clusters, duplicate flags and risk sets stay fixed. The rotations retain each cluster's cue count and inter-onset spacing while changing alignment.

The published binary exposure reproduced at **275** starts. The cap matches **270** distinct cue rows to distinct starts: only **5 of the 275** cue-positive starts share a cue row already matched to another recipient event. No event endpoint had more than one wearer onset in its cue window. The rotation mean is **147.91** matched starts (95th percentile **172**); none of 499 rotations reached 270, giving the planned add-one upper-tail `p = 0.002`. The original binary rotation mean also reproduced: **154.13**.

Thus repeated use of a cue across recipient events does not account for the reported excess. The result is limited by substantial overlap in the control support: on average **25.9%** of rotation-positive event endpoints were also inside an unshifted real cue window (maximum **37.4%**). Shifted and actual cue-window unions overlapped by **14.9%** of shifted-window duration on average (maximum **18.6%**). These rotations are not clean unexposed controls. The observed cap contrast remains larger than the rotated contrast, but its tail probability should not be read as a causal or hearing test.

The strongest alternatives remain spontaneous recipient-specific calling cycles, common social activity, and uncertain local voice attribution. T-548's IPI-near coda removal already weakens the excess, and this matching audit does not resolve whether those codas are the wearer mislabelled or similar-sized companions. Preserve the original next step: check IPI-near codas against audio or tag acceleration, then test the rule on new tags with the one-baseline-per-recipient-voice comparison fixed in advance.

The frozen plan called for date- and tag-level outputs. On coordinator instruction, this report and the public scorer omit those identifiers; only totals are published. This does not change selection or scoring.

## Reproduction

Use the exact S01 `DominicaCodas.csv` and S19A retagged CSV pinned in [join-cycle.sha256](../../experiments/join-cycle.sha256), outside the checkout. The small private edge graph is only for independent matching verification; it contains source row locators and must not be published.

```sh
python3 -I experiments/join_cycle_opportunity_cap.py "$D" --private-edges "$D/cap-edges.json"
python3 -I experiments/join_cycle_opportunity_cap_check.py "$D/cap-edges.json"
```

The independent checker uses Hopcroft–Karp rather than the scorer's augmenting-path matcher and verifies observed `270`, rotation mean `147.905812`, and `p = 0.002000` over 499 rotations. Public outputs contain only aggregate counts; source rows and pseudonymous tag/date identifiers are not redistributed.
