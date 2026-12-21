# Reproduce the frame audit

[What held and what failed](../../theories/current/frame-qc.md) · [Pre-score plan](plan.md) ·
[Slow changes](drift-plan.md) · [Fields to request](validation.csv)

Use Python 3.12 (tested 3.12.16), curl and the pinned libraries. Run from
the repository root. Pick an external folder D. This downloads about 1.1 GB
of compressed sensor entries, no audio. The output path must be new.

```sh
D="$HOME/whales-frame-qc"
Q=experiments/frame-qc
mkdir -p "$D"
python3 -m venv "$D/env"
. "$D/env/bin/activate"
python3 -m pip install -r "$Q/requirements.txt"
python3 -I "$Q/get_inputs.py" "$D/S06"
sh "$Q/replay.sh" "$D/S06" "$D/run"
diff -qr "$Q/tables" "$D/run/tables"
```

Alternatively, put the 27 original MAT files from [S06 v2](https://doi.org/10.17632/msvscjgtfp.2)
directly in $D/S06. [files.tsv](files.tsv) gives filename, SHA-256, bytes,
inclusive ZIP offsets and fallback URL. The existing [range reader](../lead-runs/fetch.py)
checks entry names and digests. Direct links returned HTTP 403 during this
audit. The [versioned ZIP](https://data.mendeley.com/public-api/zip/msvscjgtfp/download/2)
worked by range. A reordered archive may require manual extraction. All
results are derived summaries. [Credit](../../SOURCES.md#s06-depth-and-posture)
Jacobs et al., Dominica Sperm Whale Project and collaborators, 2024, CC BY 4.0.

The [driver](replay.sh) runs synthetic checks, both full panels, an independent
implementation and table verification. Same platform and package versions
reproduced the tables byte for byte. SVD and rounding can change final decimals
on other platforms. Compare integer counts first.

| Panel | Early | Later |
|---|---:|---:|
| Files / dates | 16 / 7 | 11 / 7 |
| Eligible windows / simulated copies across all conditions | 7,624 / 8,214 | 4,073 / 4,311 |
| 20° steps recovered on stable copies at 15° | 621/645 | 380/384 |
| Sharp windows flagged at 15°, no insertion | 24/1,448 | 6/669 |
| Slow conversion runs | 41 | 19 |

### Order and checks

- Local commit 1ff9084 fixed the design and manifest before scoring. Commit
  42b7fe7 froze both implementations and the additional drift plan after the
  early results. Commit 96d8f73 fixed drift code and tests before later data.
  Hashes refer to the local history. Patch application may change commit IDs.
- The early SciPy call needed a single angle column. An exact equality test
  for unchanged gravity under yaw required a 1e-14 floating tolerance. Both
  were corrected before later scoring. No cutoffs or sampling rules changed.
- [check_motion.py](check_motion.py) was written independently from the plan
  with orthogonal projection, atan2 angles and explicit two-coordinate rotations.
  [verify.py](verify.py) checks 20 columns per file. [drift.py](drift.py)
  fits the same conversion with normalized vector pairs and SVD. No independent
  implementation constitutes a new encounter.
- [paired.py](paired.py) and the plotted sw16_133a example were added after
  seeing both panels. They are descriptive checks. The paired comparison uses
  identical boundary times in the original and its copies, including overlaps
  with sharp controls. Positive sign on even tile indices, negative on odd.

### Tables

- [recordings](tables/recordings.csv) has one row per input. Exclusions are
  sequential. bad_pair and bad_fit count native samples after the release cut
  has been applied. Geometry rejects near-parallel vectors. invalid_seconds
  concerns first samples only. map_varies counts otherwise usable tiles with
  C over 0.5° from its initial value. x_P, y_P and z_P count stable 20° hits.
- [thresholds](tables/thresholds.csv) gives counts J and P with denominator n.
  jump, persistent and difference = J rate minus P rate are equal-date means,
  with 95% percentile bootstrap and leave-one-date-out bounds. Each axis is a
  copy, not a new window. [dates](tables/dates.csv) gives totals at 15°.
- [runs](tables/runs.csv) scans conversion at one-second resolution. Intervals
  are in file seconds, both endpoints included. [impact](tables/impact.csv)
  measures differences between net triad angles by separation and map variation.
  [example_path](tables/example_path.csv) contains the subsampled excursion.
- [examples](tables/examples.csv) includes all P alerts on sharp windows at 15°
  and selected reversals. centre is the strongest reversal-qualified turn where
  possible, otherwise the largest forward change. P_at and J_at identify score
  peaks, −1 if no positive score. A near score is a maximum within 2 s of any
  qualifying centre. [misses](tables/misses.csv) lists all failed stable 20°
  steps at 15°. [paired](tables/paired.csv) counts new and lost flags.
- Full output in each panel includes tiles.csv (all eligible originals),
  copies.csv (all inserted cases), paired.csv (matched controls), files.csv
  and dates.csv at every threshold, varying_pairs.csv and map_steps.csv.
  A header-only map_steps file means no sharp plateau transitions qualified.
  Non-evaluable times are outside these denominators.

### Scope relative to current work

See [comparison matrix](related.md). Artificial tag shifts have prior art
in [Zhang et al.](../../SOURCES.md#sframe-methods). This test concerns the
S06 conversion and its failure modes under maneuver controls. It establishes
neither a new biological finding nor priority for the idea of synthetic shifts.


### QC use on another motion analysis

For a time window [a, b] in **the same MAT file clock**, recover C on the
native sensor grid as in audit.mapping and compute the maximum distance from
the first valid C inside the window. Report missing geometry, check whether
it crosses a changing segment in runs.csv, and compare the endpoint under
the published and locally frozen conversion. Treat 0.5° here as an analysis
stratum, not a biological error tolerance. Record all exclusions and report
sensitivity with and without review flags. A missing row, a tile boundary,
a subthreshold score or a fixed conversion cannot certify attachment.
Use seconds from this file, with no acoustic timestamp offsets.
