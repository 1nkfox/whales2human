# Review-window coverage by local role

**Status:** exploratory methodological addendum to PR #2, planned 20 December 2026.  
**Base:** `origin/main` at `797ff6b6f8d7798e043879f7a396632f7cf1ff09`, not the older recipient-latency branch.  
**Prior viewing:** S01/S05 and the published PR #2 report were inspected before this plan. This is therefore not independent biological replication.

## Question and rival explanations

In the published expanded review windows, are complete five-click prefixes more frequent than expected after a uniform circular shift of the windows, and is any excess carried by S01 role 1 (putative wearer) or roles greater than 1 (other local voices)?

- **Coverage explanation:** the pressure-defined windows preferentially contain other-voice annotations, so they can help find calls missed by the original table.
- **Annotation/role explanation:** the apparent excess mainly reflects wearer-labelled or otherwise clustered annotations; the windows do not specifically improve other-voice coverage.

This audit cannot establish that a whale heard a call, that an unmarked interval was silent, or that a recipient responded.

## Frozen observations and metric

- Unit: one S01 CSV row with at least five clicks on a tag represented in `experiments/recipient/windows.csv`. Use the first click through click five, with the existing exact `TsTo + ICI` tick arithmetic. Rows are annotated codas, not independent encounters.
- Scope: the 12 tags shared by S01 and the window index (128 windows). Exclude the six `103a` windows because S01 has no `103a` rows; do not silently substitute S19A labels. Keep all windows, including `check_tail=1`, to match the expanded schedule. Report the tail rows separately.
- For each tag, obtain the S06 sensor length with the existing `forecast.sensor` release-buffer rule. Use the unbracketed `selection.audit_tag` semantics: prefix start and click five must lie in `[0, sensor_length)`, and a complete prefix must fit inside one window (`start <= first` and `fifth < end`).
- Primary counts: observed complete prefixes and expected complete prefixes, separately for role 1 and role >1, aggregated over tags. Expected coverage is the existing control: for each prefix duration `d` and window length `L`, add `max(0, L-d)/T`, where `T` is that tag's sensor length. Also report per-tag and per-date counts, the number of windows with a complete prefix, and leave-one-tag-out observed/expected ratios.
- Secondary sensitivity: collapse rows with identical `(tag, TsTo, nClicks)` to one annotated onset/count group. Keep one row for the all-role count; omit conflicting-role groups from both role strata and report their number. Separately exclude `check_tail=1` windows. These are sensitivity checks, not replacements for the primary counts.

## Verification and stopping rule

1. Commit this plan before calculating the role-stratified outcome.
2. Add a small replay using the existing `dialogues`, `sensor`, and `audit_tag` functions, with synthetic half-open-edge and role-stratification tests in `experiments/test_review_window_roles.py`; run them before the real replay.
3. Independently reimplement the observed/expected arithmetic without importing the replay, and compare every tag's counts. Verify the S01 SHA-256 and each downloaded S06 SHA-256. Preserve failures and exclusions.
4. A role-specific coverage claim requires the other-role observed count to exceed its circular-shift expectation and to remain positive after leaving out each tag. If that sign is unstable, or expected coverage is too small to interpret, report **inconclusive**. In all cases report the descriptive result and the annotation-coverage limitation; do not promote this audit to a discovery without new independent encounters.

## Reproduce

With Python 3.12, NumPy and SciPy available, and raw inputs outside the checkout:

```sh
D="$HOME/whales2human-inputs"
python3.12 -I experiments/lead-runs/fetch.py "$D" sensors
python3.12 -I experiments/review_window_roles.py "$D"
python3.12 -I experiments/review_window_roles_check.py "$D"
```

The replay writes no raw sensor or audio files into the repository. The expected S01 digest is `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`; S06 digests are pinned in `experiments/inputs.sha256` and `experiments/recipient/inputs.sha256`.
