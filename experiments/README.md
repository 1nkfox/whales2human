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

## Cumulative turning

[T-59](../theories/failed/cumulative-turn.md) compares two forecasts of
the tag wearer's next three seconds. See the [plan and decision log](cumulative-turn-plan.md)
and [scorer](cumulative_turn.py). Run from the repo root. Use an external
directory for the files (about 403 MB). Tested with Python 3.11.7.

```sh
D="$PWD/../turn-inputs"
mkdir -p "$D/S01" "$D/S06" "$D/S59"
python3 -m venv "$D/env"
"$D/env/bin/python" -m pip install numpy==2.3.3 scipy==1.16.2
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
F=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$F" -o "$D/S59/$F"
while read -r id file; do
  curl -fLsS "https://data.mendeley.com/datasets/msvscjgtfp/2/files/$id/file_downloaded" -o "$D/S06/$file" || break
done <<'FILES'
2c31b89a-60b6-49cf-8d41-097e9b534d3e sw14_106aprh10.mat
389922a9-6923-407e-8d69-f834061e4108 sw14_114bprh10.mat
db0de7b4-56c8-41eb-826a-b4d0aa7cbc72 sw14_119aprh10.mat
85d44da1-2cd0-4687-88bf-d35bede7abf4 sw15_061bprh10.mat
db5224fd-a9de-4309-a43d-734e19d1a3d3 sw15_078aprh10.mat
20d25476-9dbb-46b5-bffc-28552848707f sw15_085aprh10.mat
47108743-c5e1-4ebc-a4c4-f35ef2bf8df0 sw15_090bprh10.mat
7afdebfe-4510-4aac-b3ce-c891c653445e sw16_103aprh10.mat
FILES
"$D/env/bin/python" -I experiments/cumulative_turn.py "$D" --events --transfer
```

The two CSVs are from [Sharma et al. S01](../SOURCES.md#s01-dominica-dialogues)
and [Assayag et al. S59](../SOURCES.md#s59-incoming-calls). If a direct tag
download fails, save the eight files above from [Jacobs et al. S06 v2](https://data.mendeley.com/datasets/msvscjgtfp/2)
under `$D/S06`. No manual calls to adjudicate. The script checks
[launch hashes](inputs.sha256) and [two more hashes](cumulative-turn.sha256)
before parsing. Omit `--transfer` to skip sw103a or `--events` for summaries.

- Expect 528 development forecasts. Mean absolute error in degrees is
  3.628527 without and 3.632023 with the pulse change. The rotation tail is
  448/1000. Expect 22 transfer forecasts at 4.349179 and 4.349305.
- Event lines give tag, current and previous S59 rows (header = 1), capped
  contrast in milliseconds, prior and observed turns, both predictions and
  both absolute errors in degrees. Pair lines give tag, larger and smaller
  contrast rows, turn difference and difference after subtracting the baseline.
  Each printed saving is baseline error minus extended error.
- The [F02 timing check](../theories/failed/descent-command.md#timing-check)
  uses S01 rows instead. It prints the zero-based start index, depth, pitch
  and depth changes at 20 and 30 seconds. Expect +3.09 and +4.90 m on row 1784.

## Checking the measurements

The [measurement report](turn-measurement.md) and [plan](turn-source-plan.md)
challenge the [same failed forecast](../theories/failed/cumulative-turn.md).
All matches use development dates only. No manual matching or external code.

**Two-clip example, about 2 MB of audio.** Use the environment and
[S59](../SOURCES.md#s59-incoming-calls) CSV from [above](#cumulative-turning).
The example needs no other annotation or sensor files.

```sh
mkdir -p "$D/S07"
W=https://huggingface.co/datasets/orrp/DSWP/resolve/a2e5d6dd02fc60343e1288c33314e14e8b7aa5be
curl -sS -fL --retry 3 --fail-early "$W/[1411-1412].wav" -o "$D/S07/#1.wav"
"$D/env/bin/python" -I experiments/turn_sources.py "$D" --example
```

Expect S59 rows 200→201, 1.475 ms in the table vs 0.08333 ms and
0.45000 ms in the two envelope searches, before capping. Peak lines
give clip, channel, mark index, delays in samples, signal to noise in dB
and peak relative to full scale in dB. The [WhAM archive](../SOURCES.md#s07-wham-clips)
does not supply the row links. Only the full run checks the other clips.

**Full check.** Use the same two CSVs and seven development sensor files
as the turn replay. The first command works without audio. For the last
two use the `W` and `S07` directory above (198 MB total). The [reader](turn_clips.py)
checks SHA-256 of concatenated binary SHA-256 digests in numeric clip order
before decoding.

```sh
"$D/env/bin/python" -I experiments/turn_sources.py "$D"
curl -sS -fL --retry 3 --fail-early "$W/[1204-1422].wav" -o "$D/S07/#1.wav"
"$D/env/bin/python" -I experiments/turn_sources.py "$D" --audio
```

- [Tag check](turn_sources.py) · Expect 266 links and 74 paired forecasts,
  six threshold disagreements, 24 strict pairs and no positive distance
  bound. Reading lines give tag, current and previous S59 rows on A then B,
  capped changes, absolute error in ms and stricter screen. Flip lines
  show uncapped differences. Agreement gives count, segment pairs,
  observed and rotated errors and a table of large flags on A then B.
- Audio · Expect 169 clip matches and 15 pairs. Clip lines give search,
  current and previous S59 rows, respective clip numbers, capped reference,
  uncapped change across both channels and each channel separately in ms,
  sample lags for each opening and shifts between and within openings.
- Forecast sensitivity · Expect 89 covered rows, five originally large,
  85 contrasts that can change. Date lines give coverage and savings with
  the replacements, best possible covered and best possible unrestricted
  test inputs, then unrestricted bounds omitting the date. With audio,
  expect refit savings of −0.002046° and −0.004107°, and an upper bound of
  0.032252° rounded up for selective refits at 256 intervals. The replay
  also prints bounds with 1 and 4,096 intervals and checks them against
  direct fits including 200 seeded mixtures per date.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
