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

## Next-role forecast

[T02](../theories/failed/next-role.md) uses the same [S01](../SOURCES.md#s01-dominica-dialogues) CSV and the seven development dates described above. The six later dates remain excluded. The [frozen plan](next-role-plan.md) defines the cue, four-second horizon, history features, date-wise logistic scoring, deletion sensitivity and cyclic rotation control.

```sh
python3 -I experiments/next_role.py "$D/S01/sperm-whale-dialogues.csv"
```

The command verifies the source SHA-256 before reading. Expect **1,503** candidate nonwearer rows, **230** issued opportunities, **174** scored opportunities on six dates and **56** censored rows: 51 with no marked start, two tied starts and three ambiguous targets. The date 2014-04-24 has no scored opportunities.

The primary equal-date Brier comparison is **0.210774** for history alone versus **0.219640** after adding the split flag, a gain of **−0.008866**. All six evaluable date gains are negative. The 999-draw rotation control reports mean null gain −0.000805, upper tail **0.983**, 165 movable opportunities across 25 movable blocks, 95 of them in 8 mixed blocks. A complete run also prints per-date fold scores, date-deletion scores, source-row locators, predictions, misses and counterexamples.

The first backward reselection incorrectly counted 175 scored rows because it missed the cross-role tied history at rows 1998/1999 before cue 2001. The corrected gate-2 result above is the expected output. This replay checks the same annotated recordings; it is not biological replication.

### Attribution-sensitivity replay

The [frozen sensitivity plan](next-role-sensitivity-plan.md) at commit `75e6ab2` keeps the selection and scoring contract fixed, then applies four post-selection censorship masks for the role-label concerns linked in [T02](../theories/failed/next-role.md#sensitivity-to-disputed-role-labels). With the same external CSV, run:

```sh
python3 -I experiments/next_role_sensitivity.py "$D/S01/sperm-whale-dialogues.csv"
```

Expect the unchanged unmasked selection of **230** issued opportunities, then kept issued/scored/censored counts of **229/173/56**, **224/171/53**, **219/163/56** and **213/160/53**. In that mask order, equal-date gains are **−0.008770**, **−0.008734**, **−0.007783** and **−0.007652**; rotation tails are **0.989**, **0.994**, **0.930** and **0.946**; support passes in all four. The third mask exactly reproduces the published 2014-04-29 deletion. This post hoc replay reuses the same recordings and is not biological replication.

### Fixed-model transfer replays

The fixed-model transfers in [T02](../theories/failed/next-role.md#fixed-model-transfer-coverage-in-april-and-may) are descriptive coverage-only checks. They are not independent biological replication or confirmation. Use **Python 3.12** exactly; the scripts reject other interpreter versions, keep raw inputs outside the checkout and verify source hashes before reading.

Fetch the pinned S01 and S22 CSVs and run the April replay:

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S01" "$D/S22"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S22/dswp-2014-2016-retagged-maor-2025.csv"
python3.12 -I experiments/next_role_april.py "$D/S01/sperm-whale-dialogues.csv" "$D/S22/dswp-2014-2016-retagged-maor-2025.csv"
```

Expect the pinned S22 SHA-256 to verify, **134** `sw103a` rows in **14** recording segments and zero malformed or invalid recordings. The selection funnel is **87** candidates, **9** issued, **7** censored and **2** scored. Both scored rows are nonsplit; history Brier is **0.276051**, augmented Brier **0.276941**, gain **−0.000890**, and the 999-rotation upper tail is **0.531**. The correct interpretation is coverage only.

For May, place exactly the 27 launch-inventory worksheets listed under [Other recordings](#other-recordings) in `$D/S04`; do not add the overlapping `sw140b_Coda_19`, `_21` or `_26` views or any audio. Then verify every worksheet checksum, create an isolated Python 3.12 environment with `xlrd==2.0.2` and run the fixed-model transfer:

```sh
mkdir -p "$D/S04"
grep '  S04/' experiments/inputs.sha256 | (cd "$D" && shasum -a 256 -c -)
python3.12 -m venv "$D/.venv-next-role"
"$D/.venv-next-role/bin/python3.12" -m pip install xlrd==2.0.2
"$D/.venv-next-role/bin/python3.12" -I experiments/next_role_transfer.py "$D/S01/sperm-whale-dialogues.csv" "$D/S04"
```

The script itself requires Python 3.12 and xlrd 2.0.2. Expect all 27 worksheets to be inventoried, the eight blank-role worksheets and the two source-uncertain worksheets to be accounted without entering a scoring panel, and no malformed worksheet. In the primary panel expect **122** candidates, **39** issued, **11** censored and **28** scored rows, with edge exposure left 12 and right 3. On 2018-05-20 expect 19 scored rows, history Brier **0.212302**, augmented **0.215636**, gain **−0.003334**; on 2018-05-23 expect 9 scored rows, history **0.177165**, augmented **0.182824**, gain **−0.005659** and zero split openings. The primary rotation tail is **0.909**.

The alternative panel expects **92** candidates, **29** issued, **11** censored, **18** scored and rotation tail **0.917**; its 2018-05-20 arithmetic gain is **+0.005512** but every scored row is nonsplit and every outcome is nonwearer. The leave-out-25 panel expects **78** candidates, **25** issued, **10** censored, **15** scored and rotation tail **0.914**; its 2018-05-20 gain is **−0.005233**. In all panels the 2018-05-23 score is as above with zero split openings. Keep the dates separate. The equal-date means printed by the script average the date scores equally; they are distinct from the script's secondary pooled row-level score and are descriptive arithmetic summaries, not confirmation. The output is coverage only for the reasons in [T02](../theories/failed/next-role.md#fixed-model-transfer-coverage-in-april-and-may).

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

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
