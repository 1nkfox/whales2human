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

One event can appear on multiple tags. W01 keeps the first view of equal-length Dominica or May sequences whose gaps differ by less than 2 ms on different recorders that day. A study assigning calls to wearers must instead exclude disputed credits. Never count multiple views as independent evidence. The [T02 follow-up](#opening-wait-and-voice-check) has also scored 12 April 2016 in S22, a date outside the dialogue file. The dialogue table is a partial annotation. An empty interval cannot establish silence.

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

## Two tags

The [T02 report](../theories/current/two-tag-order.md) uses two standard-library scripts. Get [S01](../SOURCES.md#s01-dominica-dialogues) as in [the first example](#start-with-one-file). Both scripts verify input hashes. Run from the repository root with Python 3.11 or newer. No manual labels or model fitting are needed.

```sh
D="$HOME/whales2human-inputs"
python3 -I experiments/two_tag_order.py "$D/S01/sperm-whale-dialogues.csv"
```

Expect **319** matched calls, **37** close pairs, **36** abstentions and one pair inside the gap. The [original plan](https://github.com/gulldan/whales2human/blob/2b76f43/theories/current/two-tag-order.md) required at least 20 inside or just after the gap. The script checks [the derived table](two-tag-starts.csv) row by row. `--write` regenerates it. Row numbers include the header. `s_a_ms` and `s_b_ms` measure Y minus X on each tag. `d_diff_ms` is the absolute difference of those lags. Only the row with blank `abstained` enters the planned score.

The first line is a synthetic check of the [lag correction](../theories/current/two-tag-order.md#correcting-the-chance-comparison). With a 2.2 ms contrast and 100 ms opening gaps, the source screen makes a just-after entry impossible. Even 20 inside entries on two simulated dates provide no support. For the observed pair expect `inside+reversed expected 0.2317` after screening, versus 0.06 unfiltered. The original and corrected inside-versus-after comparisons both give p = 1.

### Opening wait and voice check

Keep the first script's checked table. Get the additional [Assayag et al. file](../SOURCES.md#s22-dswp-retagged-table) outside the checkout. These [follow-up checks](opening-wait-plan.md) reuse known recordings. Their pulse comparison uses the spacing of pulses **within** clicks. The forecast uses gaps **between** clicks and start times of calls.

```sh
mkdir -p "$D/S22"
T="$D/S22/dswp-2014-2016-retagged-maor-2025.csv"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$T"
python3 -I experiments/opening_wait.py "$D/S01/sperm-whale-dialogues.csv" "$T" --trace
```

- **Voice check.** Expect 21 of 37 pairs above the contrast threshold on both tags with agreeing copies. Of 73 within-call controls, 14 also cross the threshold comparing one tag to the other. Rows 2720/2721 and 2790/2791 have margins −30.317 and −34.614 ms. Moving Y to its second mark gives +50.262 and +45.978 ms.
- **Forecast.** Expect 178 forecasts, 165 observed returns and 150 with rotation controls. On those 150, 15 improve and 13 worsen. Mean absolute errors in ms, averaging dates equally, are 2036.953 with Y alone, 1757.812 with both clocks, 1757.625 with the previous opening gap and 1758.180 after rotating gaps. The decision is inconclusive.
- **Trace.** Each `forecast` line gives S01 rows for X, Y's return, the previous X and the two previous Y starts in time order, then the actual wait, Y-only, shared and gap forecasts, mean rotated **error** (all in ms), and the post-scoring pulse check. `None` means no other issued forecast in that recording. `unscored` gives X and the reason. `pair` gives X on A/B and Y on A/B, the pulse decision and the two X-minus-Y contrasts. Omit `--trace` for summaries.

The separate transfer uses only sw103a on 12 April 2016 from S22. Run the same command with `--transfer`. Row numbers in this mode refer to **S22**, header included. Expect 2 issued, 1 observed, 0 changes. The observed wait of 109.5 ms gives 218.1 ms absolute error for both clocks together, the gap rule and the rotated control.

```sh
python3 -I experiments/opening_wait.py "$D/S01/sperm-whale-dialogues.csv" "$T" --transfer --trace
```

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
