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

## Recipient pace

[T02 · next marked opening](../theories/failed/recipient-pace.md) tests the
[frozen forecast](recipient-pace-plan.md) and a later [hindsight bound](recipient-pace-check.md).
Use the external `D` and [S01 dialogue CSV](#start-with-one-file) above.
From [Jacobs et al., S06 v2](../SOURCES.md#s06-depth-and-posture) manually
download the `prh10.mat` files in [inputs.sha256](inputs.sha256) except
`sw15_078bprh10.mat` into `$D/S06/` with their original names. No audio or
manual event selection. [recipient_pace.py](recipient_pace.py) checks all 12
inputs before scoring. Tested on macOS with Python 3.14.11.

```sh
python3.14 -m venv "$D/pace-env"
"$D/pace-env/bin/python" -m pip install numpy==2.4.4 scipy==1.17.1
"$D/pace-env/bin/python" -I experiments/recipient_pace.py "$D" --details
```

Omit `--details` for just the counts and scores. With it, `cue` lines give
one disposition per incoming start. The tables identify previous, incoming
and next CSV rows (header = 1), arrival lag, interleaving flag, observed span,
both predictions and absolute errors in ms. For a hand check sum `ICI1` to
`ICI4` on rows 1759, 1760 and 1761: **1,178.30 / 171.20 / 1,178.43 ms**.
The first five arrivals use `TsTo` plus cumulative gaps. A competing click
must be on another row, within 2 ms and already marked at the cutoff; for
outcome quality include the 2 ms after target click five. Cross-tag disputes
are a retrospective source screen.

For activity count starts in the preceding 16 s of that exact `REC`. Use
only the immediately preceding spans for trend and other-voice history, with
missing flags for unavailable openings. Sensor sample `i = floor(10 × TsTo) − 10`
is zero based; take medians at `i−4…i` and `i−54…i−50`. Apply the release
cuts in [dive.py](dive.py). Fit on other dates only. The final `hindsight`
lines describe a separate calculation that uses outcomes.

| Run | Scored | Repeat / history / with cue, ms | Best common blend saving vs repeat, ms |
| --- | ---: | ---: | ---: |
| First instrument per date | 114 | 51.1192 / 99.8016 / 98.1129 | 0.7694 |
| Lag over 250 ms | 99 | 50.3745 / 97.9521 / 95.9743 | 0.5854 |
| No interleaving | 102 | 46.4781 / 93.6742 / 94.1644 | 1.0082 |
| Last instrument per date | 91 | 54.3801 / 118.8271 / 112.1562 | 1.8302 |

Expect **19/128** whole-date flips and **492/1,000** local rotations at least
as favorable, including the observation. A separate local check enumerated
consecutive wearer starts with decimal timestamps, solved augmented least
squares and bounded the blends by linear programming. All four row sets and
predictions agreed to printed precision. The command above reproduces the
published method; the second implementation was a calculation check on the
same recordings.

### Two tags and later dates

For the [follow-up](recipient-pace-transfer.md), keep that environment and
the S01 dialogue file. In `$D/S06/` include **all 12** S06 files in
[inputs.sha256](inputs.sha256) and the **ten additional** S06 files in
[recipient-pace.sha256](recipient-pace.sha256), from the same
[Jacobs et al. v2 archive](../SOURCES.md#s06-depth-and-posture). Use the
original names including `prh13` for `133b` and `134a`. Also fetch the
single [S14 table](../SOURCES.md#s14-retagged-dialogues) outside the checkout.

```sh
mkdir -p "$D/S14"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S14/dswp-2014-2016-retagged-maor-2025.csv"
"$D/pace-env/bin/python" -I experiments/recipient_pace.py "$D" --transfer --details
```

Fit once on the same 114 turns (cue coefficient **+0.053707**). The
six later S01 dates are already used; S14 `103a` is reported separately.
Read `Whale` and check `Focal` on that tag only. At 12.5 Hz, take six
samples ending at `floor(12.5 × (TsTo − lag))` for each lag of 1 and 6 s.
The additional sensor files have no release flag. We require finite data
and assume that the tag was still attached. We checked the following
values independently with decimal times and augmented least squares.

| Sample | Returns | Repeat / history / with cue, ms |
| --- | ---: | ---: |
| Later S01 | 24 | 18.3169 / 102.5896 / 95.3036 |
| Within those 24, two-tag candidates | 5 | 6.7564 / 181.2990 / 181.8061 |
| S14 only | 1 | 49.3361 / 78.3278 / 111.7538 |

`link` shows the three S01 lines and their matches as `line:role` or `-`.
For each anchored pair, `displaced` counts matches in bins −10 to −1 and
+1 to +10 seconds around the selected bin. Expect 6 linked cues on the
original dates and 10 later. Nine later triples reach `timing`. After
the margin in ms, read depth (m), pitch (radians) and their five-second
changes, first on the recipient tag, then on the other tag.

Hand check: subtract `TsTo` on lines 2797, 2798, 2799 from 2727, 2728,
2729 respectively. Remove the common 2,000 seconds and the differences
are 196.1, 201.1 and 196.2 ms. Interpolate the flanking differences at
2728 on the first clock; subtract that value from 201.1 to get **4.9131 ms**.
`positions_ms` repeats the subtraction at corresponding clicks 1–5. Only
position 1 controls inclusion. A separate local check searched the
four-dimensional gap vectors, solved for clock offset, drift and cue
margin as three simultaneous equations, and matched all 45 margins and
both sensor histories for each triple. See [interpretation and limits](../theories/failed/recipient-pace.md#can-we-check-who-made-all-three-calls).

## Fourth click

[W04](../discoveries/fourth-click.md) comes with [counts by source and day](fourth-by-day.csv). Each row records the number of sharp and mild openings, the number in each group reaching seven, the matched subset and its reference. The reference is stored in sixths because a case can have one, two or three comparison calls. Divide the sum of `expected_sixths` by six.

```sh
python3 -I experiments/fourth.py
```

The four Caribbean groups give **51/107 versus 34/1,293**, with **48/99 versus 12 expected** after matching. The summary replay does not regenerate the original pairings or the reassignment of clicks hidden by overlap. Use [the selection rules](../discoveries/fourth-click.md) and [sources](../SOURCES.md) to challenge those steps.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
