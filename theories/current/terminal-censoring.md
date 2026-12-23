# T-2019 · Does terminal truncation alter the last confirmed S06 dive?

**No boundary changed under the planned five-minute edge cuts.** In 21 previously examined 10 Hz S06 v2 profiles, each profile’s last dive with a confirmed 5-second shallow return remained detectable at the same sample after every suffix cut from 0 to 300 seconds: **0 unresolved of 189 profile × cut conditions**, and **21/21 exact boundaries at each margin**. This is a narrow negative result for these files and this cut grid, not evidence that arbitrary sensor loss is harmless.

## Measured edge distance

The result is explained by the gap from the last confirmed return to each file’s end. Even at zero trimming, the smallest last-sample-as-end duration error was **+1,209.7 s**; the median was **+5,427.9 s** (IQR **3,053.0–6,807.8 s**, maximum **+22,728.7 s**). After removing 300 seconds, every last sample was still **at least 909.7 s** after the reference return, and the median difference was **+5,127.9 s** (IQR **2,753.0–6,507.8 s**). These are signed differences between the last observed file sample and the first sample of the full-profile return run; they are not estimates of biological dive duration. Treating the final sample as the end of a dive would add the subsequent surface and recording tail to the apparent duration.

The comparison uses the 21 `prh10` files in the pinned S06 v2 subset. `sw16_134aprh13.mat` is excluded because it is sampled at 12.5 Hz. The S06 data were already examined in earlier work, so this is exploratory. Same-date tags stay together and the profiles do not provide independent biological replication.

## What this settles

The pre-set sensitivity condition required a full-profile-confirmed endpoint to become unresolved within 300 seconds and a last-sample convention error of at least 1 second. The second condition was large throughout, but **the first never occurred**. The proposed terminal-boundary sensitivity therefore did not appear under the fixed rule. The much longer positive last-sample differences show why a sensor file’s end cannot stand in for the last dive’s endpoint.

This does not test acoustic detection near the surface, whether an animal remained attached to the tag, or any effect of sound on dive timing. A stronger follow-up needs profiles whose verified file edge actually falls within a few minutes of a confirmed surfacing transition, with an independently complete view establishing the reference boundary.

## Plan and replay

[Frozen plan](../../experiments/terminal-censoring/plan.md) · [Date-by-cut aggregates](../../experiments/terminal-censoring/results.tsv) · [Scorer](../../experiments/terminal-censoring/score.py) · [Independent checker](../../experiments/terminal-censoring/check.py) · [PR #2019](https://github.com/DenisSergeevitch/whales2human/pull/2019)

From the repository root, with the 22 pinned S06 files in an external `DATA/S06` directory:

```sh
python3 -I experiments/terminal-censoring/score.py DATA/S06
python3 -I experiments/terminal-censoring/check.py DATA/S06
```

Both programs verify all 22 manifest hashes before reading the 21 10 Hz profiles. The independent checker uses a separate pure-Python trailing median and run detector and reconstructs the date-by-cut aggregate table. The scorer and checker agreed on all profile eligibility and all 189 cut conditions. The first checker attempt found a comma-versus-tab output formatting mismatch; the TSV delimiter was corrected and both commands were rerun. No result values changed.

S06 v2 is Jacobs et al. (2024), CC BY 4.0; see the [source ledger](../../SOURCES.md#s06-depth-and-posture). Only derived date-level aggregates are included, not sensor traces.
