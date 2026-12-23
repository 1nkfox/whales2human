# S06 terminal pressure-profile truncation

[T-2019](../../theories/current/terminal-censoring.md) · [Plan](plan.md) · [Date-by-cut aggregates](results.tsv)

Jacobs et al.’s S06 v2 pressure files are already examined. This replay asks whether fixed suffix cuts of an otherwise complete profile remove the last confirmed dive boundary. It uses 21 pinned 10 Hz files; the 12.5 Hz 134a file is excluded. All data are exploratory, grouped by date, and support no biological replication.

With the source files in an external `DATA/S06` folder, run from the repository root (Python 3 with NumPy and SciPy):

```sh
python3 -I experiments/terminal-censoring/score.py DATA/S06
python3 -I experiments/terminal-censoring/check.py DATA/S06
```

Expected: all 22 pinned file hashes verify, 21 profiles enter the audit, 0 exclusions, and the scorer and checker agree. Across cuts of 0, 1, 2, 5, 10, 30, 60, 120 and 300 seconds, each margin has 21/21 exact end boundaries and 0 unresolved. At zero cut the last-sample-as-end difference is median +5,427.9 s (range +1,209.7 to +22,728.7); at 300 s it is median +5,127.9 s (range +909.7 to +22,428.7). The difference is the long file tail after the last confirmed dive, not a moved dive boundary.

The input files remain external. The manifest and checksums are in [`translator/sensors.sha256`](../translator/sensors.sha256). S06 v2 terms and credits are recorded in [SOURCES.md](../../SOURCES.md#s06-depth-and-posture). Only date-level derived aggregates are published.
