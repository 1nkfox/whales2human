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

## Split switch

[T02](../theories/current/split-switch.md) tests the tag wearer's next opening
after another role's fifth arrival. Reuse the S01 dialogue CSV downloaded in
[Start with one file](#start-with-one-file) and keep the source outside the
checkout. The scripts reject a changed checksum. Tested on Python 3.11.1
with NumPy 2.2.6, no manual annotations or other dependencies.

```sh
python3 -m venv "$D/split-env"
"$D/split-env/bin/python" -m pip install numpy==2.2.6
"$D/split-env/bin/python" -I experiments/split_switch.py "$D/S01/sperm-whale-dialogues.csv" --details --sensitivity
"$D/split-env/bin/python" -I experiments/split_switch_check.py "$D/S01/sperm-whale-dialogues.csv"
```

The [frozen primary plan](split-switch-plan.md) gives seven scored returns,
0/2 after split cues and 0/5 after other cues, equal-date Brier 0 vs 0.
The [broadened sensitivity](split-switch-sensitivity.md) gives 105 returns,
7/24 vs 10/81, Brier .07866787 history vs .07750676 with cue, sign-flip 42/128.
At a one-second margin the gain reverses to −.00272153. The separate
[post hoc count](../theories/current/split-switch.md#could-shifting-the-cue-produce-just-as-many-matches)
prints four blocks, 19 returns and 1 match vs 1.333333 under rotation.
Only one block can change that count. Of 270 offset combinations, 240
tie or beat it. The planned multi-date model rotation remains unavailable.
The independent checker reproduces both sets of triples and probabilities
using Decimal timestamps and an augmented least-squares design. It also
shifts the returns instead of the cues and combines the four frequency
tables. Expect `1 observed, 4/3 expected, 240/270 tied or higher`. The
checker verifies the overall mean from the split counts in each group.
Detailed case rows give source locators (header is row one), derived labels
and probabilities. Both tests are exploratory on reused dates.

With `--details`, the [timing audit](../theories/current/split-switch.md#had-the-return-already-started)
also prints excluded matches. The sole regular-to-split match with a split
cue was already underway (rows 1783/1784/1785, −568.770 ms). With any
valid prior, expect 23/30 vs 11/88 among returns already underway and
1/6 vs 5/12 in the next 250 ms. The checker recounts each band separately.
The scores above exclude both early groups.

### Prior motion and click order

The same detailed S01 command prints all 23 early matches. Read B4−A5 as
the time the second voice finished its first short gap minus the time of the
first voice's fifth click. Seven leads exceeded 2 ms, five of 15 after
screening. The checker recomputes signed margins using decimal prefix sums.

To add the [motion comparison](../theories/current/split-switch.md#does-prior-movement-explain-the-forecast-gain),
use Python 3.12 (tested with 3.12.16). Keep `D` as above. Retrieve the seven
`prh10.mat` files below from [Jacobs et al., S06 version 2](../SOURCES.md#s06-depth-and-posture).
The following uses the public **Download All** ZIP (about 3 GB) and extracts
only those files (about 328 MiB). Skip downloading and extracting if the
files already exist in `$D/S06`. Both programs check the [pinned hashes](inputs.sha256).

```sh
mkdir -p "$D/S06"
curl -fLsS https://data.mendeley.com/public-api/zip/msvscjgtfp/download/2 -o "$D/S06-v2.zip"
for tag in sw14_106a sw14_114b sw14_119a sw15_061b sw15_078a sw15_085a sw15_090b
do
    unzip -jn "$D/S06-v2.zip" "*/${tag}prh10.mat" -d "$D/S06"
done
python3 -m venv "$D/motion-env"
P="$D/motion-env/bin/python"
"$P" -m pip install numpy==2.3.5 scipy==1.17.0
"$P" -I experiments/split_switch.py "$D/S01/sperm-whale-dialogues.csv" --details --sensitivity --tags "$D/S06"
"$P" -I experiments/split_switch_check.py "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```

Expect 7/7 primary and 102/105 broader returns with coverage. For the 102,
motion-adjusted Brier is .07107497 vs .07200714. Excluding 22 triples with
competing marks or disputed history gives .08694207 vs .08698232. Read
`mark` as two CSV rows with near-coincident clicks and `history` as a flagged
earlier row. Compare the checker's `motion` and `adjusted-screened` lines by
prior, cue and target row. The last two columns are the paired probabilities.
The [primary plan](split-switch-plan.md) and [later checks](split-switch-sensitivity.md)
record what was known before each step.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
