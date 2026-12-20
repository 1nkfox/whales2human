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

We omit `sw140b` numbers 19, 21 and 26 as overlapping views. The [input checksums](inputs.sha256) are relative to `$D` and cover all 27 spreadsheets, the five source CSVs and the 12 W02 tag files. The inventory also includes the retagged table and 2016 tag for [pitch motion](#pitch-motion). The scripts do not fetch or execute source code.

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

For the original sensor replay, download the 12 processed 2014 and 2015 `prh10.mat` files listed under S06 in [inputs.sha256](inputs.sha256) from [Jacobs et al.](../SOURCES.md#s06-depth-and-posture). Put them in `$D/S06`. Together they occupy about 577 MB. Install NumPy and SciPy in an isolated environment. The example also installs the optional May reader.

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

## Pitch motion

[Result and misses](../theories/failed/pitch-cycles.md) · [Plan and decisions](pitch-cycles-plan.md) · [Scorer](pitch_cycles.py)

From the repository root with Python 3.12, curl and unzip. The two tables are [SP1](../SOURCES.md#sp1-retagged-openings) and [S01](../SOURCES.md#s01-dominica-dialogues). Use the eight [S06 v2](../SOURCES.md#s06-depth-and-posture) files listed below. Download them individually from [Mendeley](https://data.mendeley.com/datasets/msvscjgtfp/2) or use the archive commands (3.03 GB before extraction). The script checks [SHA-256](inputs.sha256) before parsing. No hand editing needed.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S01" "$D/S06" "$D/retagged"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/retagged/dswp-2014-2016-retagged-maor-2025.csv"

# Skip the archive and loop if you already have the eight tag files.
curl -fLsS https://data.mendeley.com/public-api/zip/msvscjgtfp/download/2 -o "$D/jacobs.zip"
for tag in 14_106a 14_114b 14_119a 15_061b 15_078a 15_085a 15_090a 16_103a; do
    unzip -jn "$D/jacobs.zip" "*/sw${tag}prh10.mat" -d "$D/S06"
done

python3.12 -m venv "$D/pitch-env"
P="$D/pitch-env/bin/python"
"$P" -m pip install numpy==2.3.5 scipy==1.17.0
"$P" -I experiments/pitch_cycles.py "$D" --events
"$P" -I experiments/pitch_cycles.py "$D" --transfer --events
```

Expect **342 forecasts** with history MSE 0.12088648 and tempo MSE 0.12162882, then **26** with 0.13595929 and 0.13950681. Tested with Python 3.12.14. Omit `--events` for summaries. Each detail row gives the SP1 line (header = 1), issue tick in tenths of a second, tempo, attribution checks, observed motion, three predictions and both squared errors. A positive `partner_row` points to the second tag. S01 is unavailable for 103a. For 103a the S01 and second-tag flags default to zero because those checks are unavailable. `NA` in the pulse check indicates insufficient history or measurements.

### What gets scored

On one recorder per date, require non-focal, IDN zero, local role >1, two gaps of 20–600 ms and a span ≤1 s. Use only reported intervals for competing clicks, from 100 ms before onset through issue inclusive. Require 31 s of prior and 10 s of subsequent finite sensor coverage, respecting the [W02 release limits](dive.py) and dropping the last minute of each file. Take the earliest eligible decision, then wait at least ten seconds. These are counts of annotations excluded in sequence. The last two columns give date-specific mean squared errors.

| Date · tag | Starts | Role | Gaps | Competing | Coverage | Spacing | Scored | History | + tempo |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 · 106a | 105 | 50 | 2 | 28 | 15 | 5 | 5 | .127503 | .126077 |
| 2014-04-24 · 114b | 50 | 28 | 0 | 10 | 0 | 6 | 6 | .102132 | .105402 |
| 2014-04-29 · 119a | 95 | 59 | 0 | 6 | 0 | 17 | 13 | .059706 | .060402 |
| 2015-03-02 · 061b | 1,270 | 407 | 15 | 435 | 0 | 220 | 193 | .189309 | .189236 |
| 2015-03-19 · 078a | 182 | 70 | 2 | 54 | 0 | 31 | 25 | .125293 | .126297 |
| 2015-03-26 · 085a | 427 | 199 | 2 | 154 | 0 | 29 | 43 | .121980 | .122675 |
| 2015-03-31 · 090a | 333 | 142 | 0 | 92 | 0 | 42 | 57 | .120283 | .121312 |
| **Development** | **2,462** | **955** | **21** | **779** | **15** | **350** | **342** | **.120886** | **.121629** |
| 2016-04-12 · 103a | 134 | 47 | 11 | 27 | 0 | 23 | 26 | .135959 | .139507 |

There are 65 and 7 distinct SP1 recording labels. Labels can be truncated and several excerpts may belong to one encounter. Keep each date intact. Hold out 078a and 085a together (same wearer). Do not use the [six spent dates](#which-recordings-count). The separate 103a date has now been scored for this prediction.

### Measurement and checks

- Issue at tick `ceil(10 × TsTo) + 10`. For the next 100 pitch samples subtract a fitted straight line. With an unnormalized Fourier transform, sum the squared magnitudes at bins 2–4, double, take the square root and divide by 100. Score `ln(1 + RMS in degrees)`. The comparison windows end at issue and 100 ticks earlier. Movement at issue can include the first second since the sound began. The placebo ends its outcome strictly before click one.
- [History features and fit](pitch-cycles-plan.md#compare-the-same-forecasts) include pressure, recent motion and counts of marked starts. Add only `−log₂(first-to-third seconds)`. All scaling and fitting use training dates. No future movement, final coda length or pair label enters the forecasts. Source assignments are retrospective. Filtering in the supplied tag files may blur exact boundaries.
- Cyclic orders are drawn independently inside stretches with at most 120 s between successive decisions, including the unshifted order. Refit on rotated training cues. On transfer also enumerate the 864 rotations of the five test stretches alone. [The log](pitch-cycles-plan.md) preserves the failed and reversed controls, including the weaker-half score, and the original and revised S01 matches.
- [Attribution checks](../SOURCES.md#sp3-attribution-methods) do not select the primary sample. On simultaneous tags 266 four-gap matches fell at the three selected clock offsets versus two in the 60 displaced bins combined. Offset selection used these recordings. Of the 342 forecasts, seven had a unique, complementary and uncontested match with both five-click prefixes inside one second. A two-gap resemblance alone flagged 62 possible copies. A direct path and actual arrival at the animal remain unverified.
- Separately compare the median spacing of pulses **within** the first three clicks with earlier wearer calls. More than 0.10 ms difference flagged 230/322 and 16/22 checkable incoming calls, including all seven pairs. It also flagged 55/885 and 4/37 wearer calls, including 20/40 on 106a. Pulse spacing and role annotation may be related. See the [audit](pitch-cycles-plan.md#after-transfer-a-challenge-to-the-source-labels) for the abstentions and limits.

A separate calculation on these same files used integer nanoseconds, sine and cosine projections, and least squares with penalty rows in original units. It recovered all 368 decisions, the seven pairings, both rotation counts and the forecast errors to eight decimal places. This checks arithmetic on the same recordings.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
