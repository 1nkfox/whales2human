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

## Pulse spacing and turns

Start with the [two-recorder check](../discoveries/pulse-views.md).
Python 3.11+ and the [Assayag et al. annotations](../SOURCES.md#s-ipi-retagged-codas)
are enough. Both scripts verify the [input hashes](inputs.sha256).

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/retagged" "$D/S01" "$D/S06"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/retagged/codas.csv"
python3 -I experiments/pulse_views.py "$D"
```

Expect 263 links and 183 usable pairs. Of 68 pairs with four non-focal
marks, 13 cross 0.20 ms on one recorder and zero on both. The script prints
every pair, then repeats the count at 1 ms, reverses the second recorder's
gap order as a decoy and checks the [selected example](../discoveries/pulse-views.md#a-pair-you-can-check-by-hand).
Row numbers in both scripts start at 2 for the first data row.

For the [five-second turn forecast](../theories/failed/pulse-turn-5s.md),
download these eight `prh10.mat` files from [Jacobs et al. v2](https://data.mendeley.com/datasets/msvscjgtfp/2)
into `$D/S06` (about 387 MiB). Alternatively choose **Download All** and
extract just these filenames into that folder. That archive also contains
unrelated audio. See [S06](../SOURCES.md#s06-depth-and-posture) for credit.

```text
sw14_106aprh10.mat  sw14_114bprh10.mat  sw14_119aprh10.mat
sw15_061bprh10.mat  sw15_078aprh10.mat  sw15_085aprh10.mat
sw15_090aprh10.mat  sw16_103aprh10.mat
```

The extra [S01](../SOURCES.md#s01-dominica-dialogues) agreement check uses
the same dialogue file as W01. From the root, keeping `D` as above, run
these commands (tested with Python 3.12.14).

```sh
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
python3 -m venv "$D/turn-env"
P="$D/turn-env/bin/python"
"$P" -m pip install numpy==2.3.5 scipy==1.17.0
"$P" -I experiments/pulse_turn_5s.py "$D" --audit --details > "$D/development.txt"
"$P" -I experiments/pulse_turn_5s.py "$D" --transfer --details > "$D/transfer.txt"
"$P" -I experiments/pulse_views.py "$D" --forecasts "$D/development.txt"
```

Expect 471 development decisions (0.30612979 → 0.30626067 mean squared
log error) and 22 on transfer (0.53740822 → 0.52352900). The transfer
date is spent. Exact rotation counts are 3/800 within segments and 8/180
when preserving speaker switches. The last command also identifies 43
matched pairs used on the first tag. All exclusions, forecasts and losses
are reproducible from the released tables and tag files. In the output,
`tick` is the zero-based 10 Hz sample, `prior5_deg` ends just before onset,
`prior1_deg` ends at issue and negative `gain` marks a worse forecast.

[Plan and decision history](pulse-turn-5s-plan.md) ·
[Forecast code](pulse_turn_5s.py) · [Matching code](pulse_views.py).
The underlying audio annotation and sensor calibration are taken as given.
A separate calculation using integer times, haversine angles and augmented
least squares reproduced all 493 selections and primary forecasts to the
printed precision. A distance matrix between opening gaps gave the same
183 pairs and pulse changes. These are arithmetic checks on the same data.

### Two wearers

For the [paired comparison](../theories/failed/pulse-turn-5s.md#two-wearers-and-the-same-calls)
add `sw14_119bprh10.mat`, `sw15_078bprh10.mat`, `sw15_078cprh10.mat`
and `sw15_090bprh10.mat` from the same [S06](../SOURCES.md#s06-depth-and-posture)
archive to `$D/S06`. Use the complete output of the matching script.

```sh
"$P" -I experiments/pulse_views.py "$D" --forecasts "$D/development.txt" > "$D/views.txt"
"$P" -I experiments/pulse_turn_5s.py "$D" --paired "$D/views.txt"
```

Of 68 pairs, expect 29 with both decisions and seven buffered disagreements
with angles printed, three of which had both decisions. Mean squared errors
for the difference between log turns are 0.86592338, 0.86232811 and
0.87446360 for baseline, own cue and exchanged cues respectively. The
independent calculation also reproduced the 29 selections, all three
residual differences before and after onset and the 14 angle comparisons.

## Pulse lag in synchronized audio

The two [audio checks](../discoveries/pulse-views.md#two-possible-delays-in-one-click)
can be run separately. Keep `D`, `P` and `retagged/codas.csv` from
[above](#pulse-spacing-and-turns). [Code](pulse_array.py) · [Plan, pilot
and correction](pulse-audio-plan.md). The script verifies SHA-256 of
the concatenated binary file digests in number order, separately for
the pilot, remaining audio and clip search.

**Can we recognize the 2014 calls?** The [S07 release](../SOURCES.md#s07-wham-clips)
contains 219 stereo 120 kHz clips at least a second long. Fetch just these.

```sh
mkdir -p "$D/S07"
rev=a2e5d6dd02fc60343e1288c33314e14e8b7aa5be
for i in $(seq 1204 1422); do
  curl -fLsS --retry 3 "https://huggingface.co/datasets/orrp/DSWP/resolve/$rev/$i.wav" -o "$D/S07/$i.wav" || break
done
"$P" -I experiments/pulse_array.py "$D" --clips
```

On each channel, seek peaks 12 ms apart at minimum and eight times the
median RMS over 0.2 ms after 2.5–20 kHz filtering. Align on every peak,
then seek all four later peaks of row 3554 or 3555 within 1 or 2 ms of
the predicted times. Expect zero matches in either order. A missed peak,
overlap or unavailable audio can all explain this. No deployment inferred.

**Can the same click favor different lags?** In [S06 v2](../SOURCES.md#s06-depth-and-posture)
choose **Download All** and save as `$D/jacobs.zip`. Extract the 30 WAV
files (5.15 GB). These are contiguous parts of one 2018 deployment.

```sh
unzip -j "$D/jacobs.zip" '*/mergedwav_master_1610883135_deployment1_file*.wav' -d "$D/S06"
"$P" -I experiments/pulse_array.py "$D" --details
"$P" -I experiments/pulse_array.py "$D" --reserve --details
```

Channels start at 1, samples at 0. The lead match uses only 200 samples.
Measure lags separately by absolute autocorrelation divided by energy.
Use the strongest delay in 1–7 ms. The [lock](pulse-audio-plan.md#lock-before-files-011030)
defines thresholds and eligibility. File 030 lasts 48 s. After correcting
that input check the first 19 evaluation files reproduced byte for byte.
Both sets are now spent. Absent count keys mean zero.

| Count | Pilot 001–010 | Evaluation 011–030 |
| --- | ---: | ---: |
| Channel 3 peaks → three-channel matches | 7,098 → 3,022 | 13,245 → 4,478 |
| Six-click groups → stable on channels 3 and 4 → also stable on 5 | 240 → 20 → 12 | 300 → 12 → 6 |
| Matches → groups with channel 4 one second late | 1,100 → 0 | 1,622 → 0 |
| Both peaks ≥0.10 → winners ≥0.30 ms apart | 922 → 203 | 1,110 → 278 |
| Winners within 0.10 ms vs one-click shift on common support | 533 vs 383 / 800 | 615 vs 421 / 929 |
| Mutual competing peaks → persist at +10 ms | 35 → 28 | 31 → 25 |
| Targets displaced −0.50 ms and +0.50 ms | 0/84 and 1/155 | 0/107 and 0/226 |

Files 023–030 contributed no groups. On evaluation the competing-peak
fraction exceeded the average of the displaced fractions by 11.15
percentage points, 9.84–12.06 after deleting any one file. Files are
dependent. A post-score control rotates channel 4 by one through five
clicks within each group. Among eligible shifted pairs the counts were
7/406, 5/427, 1/435, 3/410 and 7/405. On reference clicks eligible both
ways, aligned vs shifted counts were 15 vs 5 of 157, 14 vs 2 of 157,
13 vs 1 of 157, 18 vs 1 of 163 and 17 vs 2 of 159.

No stable group showed a change ≥0.20 ms on either primary channel at
+8 ms. At +10 ms the pilot had 20 stable groups and no such change.
Evaluation had 12 stable groups, seven stable on all three, with one
split in file 013 at sample 8881178. The absolute changes were 0.108,
0.372 and 0.260 ms. Click four at sample 9341307 on channel 3 changed
winner from 724 to 818 samples. The two strengths went from
0.1167445 vs 0.1162709 to 0.1162043 vs 0.1167413. This reduced the
last triple's range from 104 to 45 samples, crossing the 0.30 ms limit.
A second implementation using direct-form filtering and time-domain
products reproduced the evaluation counts and all 25 persistent locators.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
