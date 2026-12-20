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

## Fourth click on unseen encounters

[T-28](../discoveries/fourth-click-new-encounters.md) scores the W04 rule, frozen in [w04-transfer-plan.md](w04-transfer-plan.md), on Caribbean encounters no launch result used. It also counts why the Mediterranean collection cannot test W01 or W04. Put each download in its own folder under `$D/downloads/`.

| Option | Source | File | SHA-256 |
| --- | --- | --- | --- |
| `--vachon` | [S14](../SOURCES.md#s14-eastern-caribbean-codas), figshare doi:10.6084/m9.figshare.19732274 | `rsos211737_si_002.xlsx` (sheet `FULL`) | `0fbb7f496d866284b99a27c052cfd535a8c3b37e035f9a6851c63679c4ff63c8` |
| `--med` | [S13](../SOURCES.md#s13-mediterranean-dialects), OSF `w39rm` | `data_MedSpermWhales_RawCodas.csv` | `6e8ddf2e64ec3082e7075de11d49690a6c6d62af62cdb3d1e6dac6ecd94437b7` |
| `--dominica` | [S01](../SOURCES.md#s01-dominica-dialogues) | `DominicaCodas.csv` | `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45` |

```sh
python3 -I experiments/w04_transfer.py \
  --med "$D/downloads/hersh2026-med/data_MedSpermWhales_RawCodas.csv" \
  --dominica "$D/S01/DominicaCodas.csv" \
  --vachon "$D/downloads/vachon2022-figshare/rsos211737_si_002.xlsx" \
  --cases experiments/w04-transfer-cases.csv --by-date experiments/w04-transfer-by-date.csv \
  --followups
```

Standard library only; we used Python 3.14.10 and it takes about two seconds. The spreadsheet is read as zipped XML; nothing from the sources is executed. Expect:

* Mediterranean: Balearic 2,752 codas, 5 with ≥ 9 clicks, 4 W01 openings, 1 mild W04 opening; Hellenic 2,539, 108, 5, 0. Clicks range 3–10.
* Implementation check on older Dominica 2005–2012: **4/11** sharp, **6/271** mild, **4/7 vs 1.00** matched, as published.
* S14: 18,063 rows; 8,625 dropped (2005–2016); 3 bad interval counts; 11 duplicate views; 9,424 kept; 712 mild and 24 sharp openings. Sharp 8/24, mild 11/712. **Matched 7/19 vs 0.33** on 9 date keys (5 up, 0 down), bootstrap 95% interval for O − E [2.67, 11.00], **VERDICT: TRANSFER HOLDS**.
* The Poisson-binomial line prints 0.0000 and says it is degenerate (only 1 of 19 cases has a nonzero peer fraction). Peer slots: 45 five-click, 7 six-click, 1 seven-click.
* Follow-ups (exploratory): day-only grouping 7/19 vs 0.33; all same-date codas with ≥ 4 clicks as the null, 8/24 vs 1.40; equal weight per date key 28.7% vs 1.2%; by recording source, 1981–1995 numeric files 4/10 vs 0.33, DSWP18 files 3/5 vs 0, other 2018–2020 sources 0/4 vs 0 (matched).

Three implementation choices are not spelled out in the plan: gaps are rounded to 7 decimals before the cut-offs, a duplicate view needs every gap within strictly < 2 ms, and the S01 implementation check applies no row checks. An independent second implementation written from the plan tested each alternative (≤ 2 ms, 2.1 ms, 5 ms; no rounding; row checks on) and every count stayed the same. It also reproduced every number above and both CSV checksums.

The two CSV outputs should match the committed files (SHA-256 `71aa89c7…ac60` for cases, `00b83d9c…e195` for the per-date table). They are derived from S14 and carry its CC BY 4.0 licence; credit Vachon et al. 2022. The Mediterranean counts are derived from S13 and carry CC BY-SA 4.0. The `expected_sixths` column works as in [fourth-by-day.csv](fourth-by-day.csv): divide its sum by six.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
