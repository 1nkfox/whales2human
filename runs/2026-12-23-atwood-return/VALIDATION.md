# Validation and interpretation boundaries

The chapter contains one original-source clock measurement, not a new observation of animals or an independently validated meaning. The two raw stereo excerpts at the focal return are overlapping pieces of the **same** recorder. Two computations and two downloads do not turn one event into two independent observations.

## What a reviewer can rerun

In a checkout of `DenisSergeevitch/whales2human` containing this contribution, from its root:

    D=/path/to/a/data-cache-outside-git
    E=experiments/atwood-return-level
    python -B "$E/verify.py" "$D" --fetch
    python -B "$E/verify.py" "$D" --fetch --full

Remove `--fetch` to run strictly offline, after obtaining the inputs. The short route verifies 16 pinned inputs, then checks the stereo match, seven earlier windows, the proportion of time actually observed and the pressure-based return to the shallow layer. Full controls also use the repository's existing SHA/crosswalk tables in `experiments/wearer-physics-archives.sha256`, `experiments/s07-join-audit/clip-rows.csv`, `experiments/frame-qc/files.tsv` and `experiments/lead-runs/motion.tsv`. Only inputs authorized at the cited origins are read; all downloaded raw data remain in the cache. No recordings, original annotations, scans or sensor tracks are redistributed in this contribution. Source owners and origin-by-origin use conditions are in the [methods](../../experiments/atwood-return-level/METHODS.md) and [historical control](../../experiments/atwood-return-level/HISTORICAL.md).

Environment used for replay: Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, openpyxl 3.1.5, xlrd 2.0.1, ffmpeg/ffprobe 7.1.6 on Linux. The scripts were prepared against upstream `4ba6d7d26373a09fb2c4e3b13b1d32fcdcd00009`; a later source change must be reviewed rather than silently substituted. The per-file inventories pin original input bytes, not just a repository's branch name. The documented commands use no personal credentials.

## What was rerun

The original source-audio and timing suite ran without network access from a freshly unpacked copy on each of two independently obtained input caches (about three minutes per run here). The two summaries were identical; fourteen original per-module outputs also matched byte for byte. Independent SQL / array implementations separately agreed on the event IDs as well as the counts for the whole-dive and shifted-clock comparisons. Tests with a missing cache, purposely mismatched input file, and an attempted cache inside the checkout stopped without substituting or overwriting data. These are software and input checks, not new encounters or a blind biological replication.

## Adverse checks retained rather than removed

- **Focal start:** pressure, roles and catalogue time do not on their own prove that two clips share a clock. The full duplicate stereo block (139,056 sample frames) does; another implementation checks it by a different match. The lead is ~159 ms **in the recordings**, not a hearing threshold.
- **Loss of earlier sound:** only 18.26/30.20 s in the interval are released; changing the amplitude normalization demotes even the known eighth. At their actual relative amplitude only 7/30 synthetic quiet two-pulse placements pass. Never replace missing or low-level audio by silence.
- **Broader coding:** consensus broad form and recorded timbre do not imply an identical physical signal. Source-text equality vs a sub-microsecond join changes one peripheral count (16 versus 17 overlaps), not the direction contrast. Two independent implementations compare the participating IDs and both pre/post movement signs. T-1155's earlier four exemplars on this same dive are not independent of the encounter or claimed as findings here.
- **Time control:** in the same two bouts retain the same 54 starts when displacing all external annotations. The expected true/+4/+8 s clean count is 15/22/23. No p-value or number of intentional replies follows. Including third-party overlaps gives 23/28/26, the same limitation. The roles, edge guard and allowable shifts are documented, including their selection history.
- **Field transfer:** 288 eligible incoming trains away from the focal date do not mean 288 different whales. Only seven entries met the selected final 300-ms condition. At the original May thresholds, 39 matched opportunities gave 3 cue and 4 no-marked-cue starts; excluding a disputed role leaves 2 and 1 in 26. Neither provides a stable response advantage. The 2005 observer-identified pair shows early and late entrances too, but lacks individual depth tracks. No shared scene between years is implied.
- **Direct body-axis specificity:** a second implementation, with float/relational joins, rotation-based body vectors and a separate check of contiguous dive depth, matched all prespecified case/control IDs, time-pair counts and pre/post endpoint angles over eight further dates. Among 265 annotated five opportunities, matched large-turn comparisons came from just one animal on two dates, not eight independent replications. Her own series had already started before the lone stricter 1+1+3.

[Study history](PLAN-HISTORY.md) · [continuation and negative results](REPORT.md) · [one-page finding](../../theories/current/atwood-return-level.md).
