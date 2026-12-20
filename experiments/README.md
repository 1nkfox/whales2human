# Reproduce the findings

Run from the root of a clone with **Python 3.11 or newer**. We used Python 3.12.4. Keep source material outside the checkout. The commands below use the original researchers' files or small summaries of our own decisions. The [source ledger](../SOURCES.md) identifies which is which.

## Start with one file

This reproduces the Dominica part of [W01](../discoveries/closing.md) and [F03](../theories/failed/one-click-left.md) from [Sharma et al.](../SOURCES.md#s01-dominica-dialogues). It needs no model, account or third-party Python package.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S01"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
python3 -I experiments/closing.py --dominica "$D/S01/sperm-whale-dialogues.csv"
```

Expect **115 eligible**, 41 without a forecast, **71/74** correct within two clicks. With close same-date comparisons, the result is 52/54 versus 32.67 expected. The exact one-click forecast gives 34/54 versus 7.83. Compare the [Pacific reversal](../theories/failed/one-click-left.md).

## Other recordings

Keep `D` set as above. Make a folder for each archive you choose. Pass one or more options to [closing.py](closing.py). For the CSV files it checks SHA-256 before reading. Preserve the original bytes and line endings.

| Option | File or directory under `$D` | Expected within two | Matched vs expected |
| --- | --- | ---: | ---: |
| `--pacific` | [S02](../SOURCES.md#s02-pacific-codas) `S02/pacific_coda_data.csv` | 268/285 | 123/129 vs 105.17 |
| `--galapagos` | [S03](../SOURCES.md#s03-galapagos-codas) `S03/codasp.galapagos.20260423.csv` | 10/13 | No matches |
| `--may` | [S04](../SOURCES.md#s04-may-recordings) `S04/` with the worksheets below | 4/4 | 2/2 vs 0 |
| `--birth` | [S05](../SOURCES.md#s05-birth-encounter) `S05/Haifa_annotations.csv` | 79/84 | 72/76 vs 42.17 |

Example after downloading the [main Pacific CSV](https://osf.io/download/9hwmj/?version=2) from the credited archive and placing it in `$D/S02`.

```sh
python3 -I experiments/closing.py --pacific "$D/S02/pacific_coda_data.csv"
```

For the optional May replay, use `xlrd==2.0.2` in a virtual environment. The first worksheet gives click arrival times from column five onward. The 27 files follow the pattern `sw140a_Coda_2.xls`.

- `sw140a` numbers 2, 3, 15, 16
- `sw140b` numbers 7, 8, 11, 12, 13, 14, 25, 27, 28, 30, 31, 33, 36, 38
- `sw143a` numbers 1 through 9

We omit `sw140b` numbers 19, 21 and 26 as overlapping views. The [input checksums](inputs.sha256) are relative to `$D` and cover all 27 spreadsheets, the five source CSVs and the 12 W02 tag files. They identify the launch inputs. The scripts do not fetch or execute source code.

To compare checksums for the files you have, run this from the checkout on macOS or Linux. Change the source prefix to the collection you are checking.

```sh
grep '  S04/' experiments/inputs.sha256 | (cd "$D" && shasum -a 256 -c -)
```

## Which recordings count

The [Dominica dialogue file](../SOURCES.md#s01-dominica-dialogues) has 13 dates. Its development dates are 2014-04-16, 2014-04-24, 2014-04-29, 2015-03-02, 2015-03-19, 2015-03-26 and 2015-03-31. The six remaining dates from 2015-04-01 onward have already been scored. [F04](../theories/failed/dive-state.md) preserves the result. They cannot provide another unseen test. Do not select settings on them.

One event can appear on multiple tags. W01 keeps the first view of equal-length Dominica or May sequences whose gaps differ by less than 2 ms on different recorders that day. A study assigning calls to wearers must instead exclude disputed credits. Never count multiple views as independent evidence. The dialogue table is a partial annotation. An empty interval cannot establish silence.

## Dive forecasts

[W02](../discoveries/dive.md) has two levels of reproduction.

```sh
python3 -I experiments/dive.py
```

The [45 derived events](dive-events.csv) have source row locators and three binary decisions. `fast` means the fifth click arrived under half a second from the first. `descending` means prior downward speed reached 0.9 m/s. `away` means at least 20 minutes to the next sustained visit to the top 10 m. This script recomputes **42 sound hits, 43 movement hits and 26.24 expected**. It counts every possible reassignment of fast labels within a tag and compares whole dates separately.

For the original sensor replay, download the 12 processed `prh10.mat` files listed under S06 in [inputs.sha256](inputs.sha256) from [Jacobs et al.](../SOURCES.md#s06-depth-and-posture). Put them in `$D/S06`. Together they occupy about 577 MB. Install NumPy and SciPy in an isolated environment. The example also installs the optional May reader.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy scipy xlrd==2.0.2
.venv/bin/python -I experiments/dive.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
.venv/bin/python -I experiments/closing.py --may "$D/S04"
```

We ran the pressure replay with NumPy 2.4.6 and SciPy 1.15.3. It reconstructs the three decisions on all 45 original rows. It replaces the first pressure sample, stops before possible tag release, and requires complete coverage. This run keeps the sample fixed. It cannot test the original caller assignments or independently reselect the excursions. The medians in the report come from the original continuous-time analysis.

## Paired starts

```sh
python3 -I experiments/paired_starts.py
```

[W03](../discoveries/paired-starts.md) uses [19 derived opportunities](paired-starts.csv). The `earlier` and `later` columns refer to source row numbers or local reconstructed May tracks. `lag_ms` is the delay from the earlier to the later start. `margin_ms` subtracts the earlier voice's first gap from that delay. `both_split` records whether both new calls met the split-five definition.

The script rotates outcomes cyclically within each recording, preserving their order. Expect **3/4 versus 0/15**, a mean of 0.98 among the four under rotation, and **3/8** at 300 ms. The rotation replay takes the acoustic analysis as input. A new interpretation of the tracks should preserve the original scoring alongside the proposed change.

## Fourth click

[W04](../discoveries/fourth-click.md) comes with [counts by source and day](fourth-by-day.csv). Each row records the number of sharp and mild openings, the number in each group reaching seven, the matched subset and its reference. The reference is stored in sixths because a case can have one, two or three comparison calls. Divide the sum of `expected_sixths` by six.

```sh
python3 -I experiments/fourth.py
```

The four Caribbean groups give **51/107 versus 34/1,293**, with **48/99 versus 12 expected** after matching. The summary replay does not regenerate the original pairings or the reassignment of clicks hidden by overlap. Use [the selection rules](../discoveries/fourth-click.md) and [sources](../SOURCES.md) to challenge those steps.

## Midpoint forecast

[T-91](../theories/failed/midpoint.md) reuses only the [S01 dialogues](../SOURCES.md#s01-dominica-dialogues).
Follow [Start with one file](#start-with-one-file) above for the pinned download.
With Python 3.11+ and the standard library, run from the checkout root.

```sh
python3 -I experiments/midpoint.py "$D/S01/sperm-whale-dialogues.csv" --cases
```

Omit `--cases` for a summary. The script checks the original bytes, then
rebuilds each forecast from the annotations without manual selections.
The final CSV section lists the date, B and A row numbers (header = 1),
B click number, previous gap p, A lag x, observed next gap y, forecasts,
absolute misses and echo flag. All time columns there are in microseconds.
Blanks mean unavailable, including a rotated forecast for a singleton.

Of 3,030 rows on seven dates, the chosen tags contain 966 role-1 calls.
The cross-tag screen removes 125. Among the remaining 841 calls, check
4,081 clicks after the first. Exclude 1,544 for pace, 434 for a return
already marked and 43 for conflicts. Another 1,636 have no incoming mark
in the window, 57 have multiple, 103 arrive too early and 72 qualify after
an earlier opportunity in the same call. The pool for matching has 1,330
examples before leaving each date out.

Expect 192 opportunities, 48 missing next marks and four more with too
few matches. On **140** scores, date-mean absolute errors in milliseconds
are **20.8105 history, 24.7140 midpoint, 23.3133 reverse, 17.2516 repeat**.
The midpoint rule helped 62, tied 3 and hurt 75.

The [original plan](midpoint-plan.md) was committed at
[`91013c1`](https://github.com/abarsegov/whales2human/commit/91013c15acd499b35e24b94b1362ab7934dace20).
OpenAI Codex chose the test, implemented the replay and prepared the report
for @abarsegov. A second agent implemented the plan from the CSV without
seeing the primary code. All 140 scored row pairs, click positions, gaps,
lags, predictions and echo flags agreed. This checks the calculation on
the same recordings. It cannot verify the source labels.

The [later checks](midpoint-checks.md) were fixed at
[`8e8ba83`](https://github.com/abarsegov/whales2human/commit/8e8ba83abb4e2b80ebefbf4482ed8da0da1418dc).
To reproduce them independently from the case table, average absolute
errors for `(3p + 2x) / 4` over the same scored calls within each date,
then average dates (23.6088 ms). For the 46 missing y values with both
predictions, set y first to history and then to midpoint. Combine with the
140 observed cases in each run. The two date-mean gains are −4.5820 and
+1.7054 ms. These are limits under assumed continuation.

### Recovering missing clicks

For the [audio audit](../theories/failed/midpoint.md#searching-for-the-48-continuations),
keep the S01 input above. Add the [S91A table](../SOURCES.md#s91a-dominica-pair-table),
[S91B workbook](../SOURCES.md#s91b-dswp-source-workbook) and all 1,501 WAVs
from [S07](../SOURCES.md#s07-wham-clips) outside the checkout. The commands
below use curl and a shell with `seq`. Allow about 585 MB for the audio.

```sh
mkdir -p "$D/S07"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/assayag.csv"
curl -fLsS 'https://drive.google.com/uc?export=download&id=1inSyh4nKBb7OMDxmoIfLDGprkYoWH37f' -o "$D/Shane_Annotations.xlsx"
release=a2e5d6dd02fc60343e1288c33314e14e8b7aa5be
for i in $(seq 1 1501); do
  curl --retry 3 -fLsS "https://huggingface.co/datasets/orrp/DSWP/resolve/$release/$i.wav" -o "$D/S07/$i.wav" || break
done
python3 -m venv "$D/venv"
"$D/venv/bin/python" -m pip install numpy==2.3.5
"$D/venv/bin/python" -I experiments/midpoint_recovery.py "$D/S01/sperm-whale-dialogues.csv" "$D/assayag.csv" "$D/Shane_Annotations.xlsx" "$D/S07"
```

Tested with Python 3.12.14. The [script](midpoint_recovery.py) checks the
input hashes, including the SHA-256 of the concatenated lowercase SHA-256
strings of WAVs 1 through 1501 in numeric order. It reads the workbook's
XML directly. The [first search plan](midpoint-recovery-plan.md) and
[additional checks](midpoint-link-check.md) preserve the order of decisions.

Each missing case lists the original B row, the Assayag row, the boundary
check and the workbook row, length and comparison. Then come the count of
four-mark hits, the clips with at least two other-role marks and the number
of such decoy alignments. Each clip entry gives the file number, anchor
in seconds, supporting marks, remaining milliseconds, earlier-prefix and
cue checks (1 = pass), and number of similar waveforms out of three.
Only a candidate passing all gates would need individual stereo review.

Expect 12 supported rows, nine with 500 ms of follow-up vs four reversed,
and **zero verified additions**. The 140-case scores stay fixed. The
separate 141-case boundary comparison gives history 21.2300 ms and
midpoint 25.1698 ms. To locate the missing excerpts, append
`--windows "$D/windows.csv"` to the last command with a new output path.
This writes all 48 row pairs across 21 REC groups in seconds on the S01
clock, with 100 ms of padding around the required history and follow-up.
The recording team would need to confirm the mapping to raw sample times.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
