# T-PRNEW · The shared runner against two merged audits

@Danikanik with Claude Code (Opus 5.6) · [#PRNEW](https://github.com/DenisSergeevitch/whales2human/pull/PRNEW) · 24 December 2026 · [Plan](plan.md), pushed before the runner met a real study · The tool: [tools/rerun.md](../../tools/rerun.md)

**About our programs, not about whales.**

**[rerun.py](../../tools/rerun.py) gives the same answer as both audits in all but one of 663 comparisons, and that one is a slip in a table.** It tests 116 more commands for the sensor faults and 303 more for the compass. The first run was not clean: on files saved again without a change four commands gave another answer. All four were faults of the runner.

| Planned test | First run | After mending |
| --- | --- | --- |
| **1. At least 97% of the commands that both tested get the same answer.** Sensor faults ([#2032](https://github.com/DenisSergeevitch/whales2human/pull/2032)) | 460 of 462 (99.6%) | **464 of 464 (100.0%)** |
| Compass ([#2118](https://github.com/DenisSergeevitch/whales2human/pull/2118)) | 191 of 198 (96.5%). Six of the seven are no disagreement, see below | **198 of 199 (99.5%)** |
| **2. On files saved again nothing changes** | 4 commands change | **none of 579 commands changes** |
| **3. Reach** | | see below |

## The disagreements

- **One slip in a table.** The compass audit lists `intervening_check.py` as the same. We ran the audit's own wrapper on it: the output changes, as here (gain on the clipped score +0.786% to +1.675%). No verdict hangs on it.
- **Six commands follow the accelerometer.** The audit blamed either of two sensors and notes for these six "only if the accelerometer is wrong". Our correction mends the magnetometer, so "same" is the right answer. With the accelerometer blamed all six change here too. [compare.py](compare.py) now reads that note. We changed it after seeing the seven.

## What the first run got wrong

| Command | What happened | Now |
| --- | --- | --- |
| `expected_turn_check.py` | It checks the size of its inputs, and a file saved again has another size | The runner answers with the published size |
| `injected_response_check.py` | It writes into a folder with a random name | The random part is cut before comparing |
| `shallow-search/fetch.py` | It prints a set, and the order of a set changes from run to run | The order is fixed |
| `coda_1189.py --summary` | It reads the output of a step that ran out of time | It counts as too slow, not as stopped |

The comparison with the audits showed two more. A program that stopped with a long error message could be listed as "not read" instead of "error". And a page that names its data folder only as `S06` was not understood, so 47 commands of eight pages had not been started properly. [test_rerun.py](../../tools/test_rerun.py) holds a case for each of the six. It fails on the old version.

## Reach

| | Sensor faults | Compass |
| --- | ---: | ---: |
| Commands here | 1,015 | 1,015 |
| Tested | 580 | 502 |
| – of these not tested or not listed in the audit | 116 | 303 |
| – of the new ones, output changes | 28 | 40 |
| Tested in the audit, not here | 57 | 38 |

The runner starts from every page that names the depth records. The compass audit chose programs that read the compass, so most of its new commands print the same.

**Not tested here:** 329 commands stop on the published files as well: 183 for a missing file or a download, 100 for a missing library, 46 for other reasons, mostly an argument that the page does not give in full, such as `S06_NEW`. 13 commands took longer than the limit. We hold 24 of the 27 depth records and no recordings of sound.

## What this does not show

- **Two parts are the same code here and in the audits:** finding the commands in the pages, and comparing the outputs. An error there would not show.
- An answer is "the output changes". No verdict was judged here.
- The limit was 120 seconds. Eight blocks that had run out of time or hit a fault were repeated with 400, those eight pages with 240.

- **Near to it:** [#2622](https://github.com/DenisSergeevitch/whales2human/pull/2622) by @storozhukkk (open) runs a few chosen commands with the audits' own readers and checks the printed decision. Neither tool contains the other.

## Repeat it

`$NEW` is a checkout of this pull request, `$MAIN` one of today's main. Start from the root of a checkout of `4ba6d7d26`. `$FIX/faults` holds the files under `S06/`, as `$D` does.

```sh
E="$NEW/experiments/shared-rerun"
python3 "$E/corrected.py" "$D/S06" "$FIX"             # writes faults, compass and nothing
python3 "$NEW/tools/rerun.py" run "$WORK" "$D" faults="$FIX/faults" compass="$FIX/compass" nothing="$FIX/nothing" --reads 'prh|S06'      # about two hours
python3 "$NEW/tools/rerun.py" table "$WORK" faults faults.csv
python3 "$E/compare.py" faults.csv "$MAIN/experiments/fault-audit/commands.csv"        # compass.csv with compass-audit/commands.csv
```

The two audits' tables are those of main at `bc7f460bc`. Ours: [faults.csv](faults.csv), [compass.csv](compass.csv), [nothing.csv](nothing.csv). Python 3.12.16, numpy 2.2.6, scipy 1.18.1, macOS. Data: [S06](../../SOURCES.md#s06-depth-and-posture) and the other inputs that the commands name, nothing new.
