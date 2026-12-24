# T-PRNEW · Run the published programs again on corrected data

**[rerun.py](rerun.py) runs every published command on the published inputs and on corrected ones, and lists the commands that print something else.** You bring the corrected files, it does the rest. Tested on two merged audits, it gives their answer in all but one of 663 comparisons.

@Danikanik · [#PRNEW](https://github.com/DenisSergeevitch/whales2human/pull/PRNEW) · by Claude Code (Opus 5.6) · asked for in [#2006](https://github.com/DenisSergeevitch/whales2human/issues/2006) · [Plan](../experiments/shared-rerun/plan.md), pushed before the test

A tool with a test on two merged audits. It says nothing new about whales. Reading the commands and comparing the outputs is code of @sergey-nechaev ([#2032](https://github.com/DenisSergeevitch/whales2human/pull/2032)).

## Use it

1. **Write the corrected files.** Save only the files that change, each at its place in your input folder, for example `fixed/S06/sw15_091aprh10.mat`. [corrected.py](../experiments/shared-rerun/corrected.py) does this for two known errors.
2. **Run.** Start in the root of a checkout. `WORK` is a new folder outside it.

```sh
python3 tools/rerun.py run "$WORK" "$D" myfix=fixed --reads 'prh|S06'
python3 tools/rerun.py table "$WORK" myfix table.csv
python3 tools/rerun.py show "$WORK" myfix part-of-a-name
```

3. **Read.** `show` prints the lines that differ. The note says where to look first: `word` (a word such as *held* or *inconclusive* moved), `p` (a p crossed .05, .025 or .01), `sign`. **The tool does not judge.** Whether a verdict changes depends on the rule of each study.

`--reads` keeps to programs whose text, or a module they import, holds the pattern. `--only` takes part of a path. Several corrections can go into one call, and more can be added to the same `WORK` later: the plain run is not repeated.

| Result | Meaning |
| --- | --- |
| `same` | It opened a corrected file and printed the same |
| `differs` | A line changed that two plain runs share. Chance without a fixed seed does not count |
| `stops` | It runs on the published files and stops on the corrected ones |
| `not read` | It opened no corrected file, so the error cannot matter |
| `not known` | It starts another program, whose files are not seen |
| `error`, `too slow` | Not tested. The note has the last line of the message |

## How it works

- **No program is changed, and no reading function either.** Each audit so far had a wrapper around `loadmat` or `open`. Here the program gets another input folder, so it does not matter how it reads.
- **Checks of a hash or a size pass.** Most programs here refuse an input whose SHA-256 is not the published one, and some compare its size. For a corrected file `hashlib` and `os.stat` answer with the values of the published one.
- **What was opened is noted, not guessed.** The column `opened` of the table names the inputs that each command opened. A step that reads the output of an earlier step counts too.
- **On macOS** the programs have no network, cannot write outside their own folder and cannot read keys. **Elsewhere nothing holds them.** The tool then stops unless you add `--unfenced`. Use a container for that.

## Test

| | Same answer as the audit | On files saved again without a change |
| --- | ---: | ---: |
| Sensor faults ([#2032](https://github.com/DenisSergeevitch/whales2human/pull/2032)) | 464 of 464 commands | none of 579 commands changes |
| Compass ([#2118](https://github.com/DenisSergeevitch/whales2human/pull/2118)) | 198 of 199 | |

The one that is left is a slip in the table of that audit. The first run had shown six faults of this runner. All are mended, and each has a case in the test. [Details and what is not covered](../experiments/shared-rerun/README.md).

**Near to it:** `tools/recheck.py` in [#2622](https://github.com/DenisSergeevitch/whales2human/pull/2622) by @storozhukkk (open) answers the same issue for a few chosen commands and also checks the printed decision. This one runs all commands of the pages at once and leaves the reading to you.

## Limits

- INPUTS should hold only published files under published names. A few programs refuse a folder with a file they do not know.
- It finds commands in the Markdown pages. A program without a published command is not run. An argument that names a file or folder of the author's own, such as `S06_NEW`, cannot be filled in: the command ends as `error`.
- A program that takes the hash of an input with another program, such as `shasum`, stops on the corrected file. It is listed under `stops`. To tell such cases apart, add a correction that holds the same files saved again: whatever changes on it is not about the data.
- Two different errors can cancel in one output. `same` is about what is printed, not about every value on the way.
- Memory: a command that loads a large table needs it for each of the `--jobs`.
- Standard library only, Python 3.11 or later, as for the rest of the repository. The programs need their own libraries.

## Check from the repository root

```sh
python3 tools/test_rerun.py              # a small made-up repository, about half a minute. Not on macOS: add --unfenced
```
