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

We omit `sw140b` numbers 19, 21 and 26 as overlapping views. The [input checksums](inputs.sha256) are relative to `$D` and cover the launch inputs (27 spreadsheets, five CSVs and 12 W02 tag files) plus the [two T-13 follow-up files](#recipient-turns). The scripts do not fetch or execute source code.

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

For the original sensor replay, download the 12 processed `prh10.mat` files from 2014 and 2015 listed under S06 in [inputs.sha256](inputs.sha256) from [Jacobs et al.](../SOURCES.md#s06-depth-and-posture). Put them in `$D/S06`. Together they occupy about 577 MB. Install NumPy and SciPy in an isolated environment. The example also installs the optional May reader.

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

## Recipient turns

[T-13](../theories/failed/recipient-turn.md) uses the [frozen plan](turn-plan.md)
and [follow-up checks](turn-checks.md). Get the S01 dialogue CSV as in
[Start with one file](#start-with-one-file). From the [S06 v2 archive](https://doi.org/10.17632/msvscjgtfp.2)
place the W02 `prh10.mat` files under `$D/S06`. The replay needs all except
`sw15_078bprh10.mat`. If using Download All, unzip outside the checkout
and place the eleven files directly in that folder. There is no need
to open the audio. The script checks [SHA-256](inputs.sha256) on each
input. There are no manual event selections.

Run from the repository root with Python 3.12 (tested on 3.12.13).

```sh
python3.12 -m venv "$D/turn-env"
"$D/turn-env/bin/python" -m pip install numpy==2.4.6 scipy==1.15.3
"$D/turn-env/bin/python" -I experiments/recipient_turn.py "$D" --details > "$D/turn.txt"
grep -E '^(Date means|Shift mean|Date jackknife|Slow larger)' "$D/turn.txt"
awk '$1 == "primary" && $11 > $10' "$D/turn.txt"
```

The last command lists the 141 cases where adding tempo increased absolute
error. Omit `--details` for summaries and matched pairs only. Expected
date-averaged errors in degrees, in output order, are as follows.

| Set | Forecasts | History | History and tempo | Saving |
| --- | ---: | ---: | ---: | ---: |
| Primary | 310 | 7.020983 | 7.261514 | −0.240531 |
| Settled, refit | 157 | 7.010718 | 6.551424 | +0.459294 |
| Alternate tags | 311 | 9.999844 | 10.197080 | −0.197237 |
| Mixed dates, added after scoring | 291 | 7.767547 | 7.645964 | +0.121583 |

The primary shift mean is −0.034193° with upper tail 0.993. The
delete-date jackknife SE is 0.393100°. Expect 8/16 larger turns after
the slow member of a local pair. The alternate run replaces 106a,
119a, 078a and 090a with 106b, 119b, 078c and 090b respectively.

Each detail line gives set, date, S01 row (header is row one), slow flag,
previous ten-second turn, turn since click one, observed next turn,
two forecasts, two absolute errors and a post hoc three-second pre-onset
angle. The last column played no part in selection or prediction.
For a direct check on row 1777 use the 085a file. At zero-based sample
`i`, average the ten vectors through `i` with components
`(cos(pitch) cos(head), cos(pitch) sin(head), sin(pitch))` in radians.
The angle between the averages at 93983 and 94083 is 100.802413°.
At 93948 and 93978, before the first click, it is 9.164939°.

As an independent arithmetic check, a separate local implementation
parsed the intervals as fractions, screened clicks by row ID, measured
angles with the cross product and dot product, and solved augmented
least squares with a free intercept. It agreed on all 310 primary row
IDs, tempo flags, measured turns, forecasts and errors to the six
decimals printed. The included [replay](recipient_turn.py) uses decimal
times, sorted click counts, normalized dot products and a ridge solve.
Both calculations reuse the published role assignments and recordings.

### Check the prior movement and the separate date

Keep the original inputs. Add [Jacobs et al.](../SOURCES.md#s06-depth-and-posture)
`sw16_103aprh10.mat` from the same archive to `$D/S06` and the
[Assayag et al. table](../SOURCES.md#s13a-retagged-dialogues) as follows.

```sh
mkdir -p "$D/S13A"
F=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$F" -o "$D/S13A/$F"
"$D/turn-env/bin/python" -I experiments/recipient_turn.py "$D" --followup --details > "$D/followup.txt"
grep -E '^(Path >=|Strict without|Fast candidate|Locked by|Transfer |Offsets)' "$D/followup.txt"
```

In the extra output, `wearer` holds out each known wearer and `strict`
refits on the 120 cases that also passed the full path check. Expect
7.063876° vs 7.322409° and 4.394317° vs 4.319137° respectively. Each
`path` line gives date, S01 row, maximum separation between any two
axis estimates and the same quantity using only estimates before onset.
Of 157 paths, 37 spanned 10° and 35 did so before onset.

The `transfer` lines identify S13A rows and recording labels. Models
trained on the original 310 cases gave 5.426264° vs 6.059135°.
All 21 test labels were slow, so all 20 shifts tied. This 2016 date has
now been scored. A separate calculation used pairwise chord lengths
to check all 157 paths and augmented least squares to check all three
additional forecast tables. The values agreed to six decimal places.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
