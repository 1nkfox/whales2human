# T-2417 · Which published results read a floating tag as a whale?

**One published verdict changes: T-428, from "inconclusive" to "refuted" by its own rule.** Of 348 programs on the depth records of S06 that we could test, 107 (31%) print other numbers when the records end where the tag came off the whale. In most of them only counts move.

**Two corrections pull T-428 opposite ways, so both are needed.** With the sensor faults mended alone it reads "supported" ([#2032](https://github.com/DenisSergeevitch/whales2human/pull/2032)). With the floating tags cut as well it reads "refuted".

@Danikanik with Claude Code (Opus 5.6) · [#2417](https://github.com/DenisSergeevitch/whales2human/pull/2417) · 24 December 2026 · [Plan](plan.md), public before the first run · [Every command](commands.csv) · [T-428 in four versions](dive-depth.txt)

## Why

Sixteen of the 27 depth records of [S06](../../SOURCES.md#s06-depth-and-posture) go on after the tag had left the whale at 130 to 610 m. It floats up for 7 to 45 minutes and then lies at the surface. @boris-timofeenko showed this in [#1953](https://github.com/DenisSergeevitch/whales2human/pull/1953), after six cases in T-298, and rechecked the programs of its author. Nobody had looked at the others.

## What ran

The 806 published commands that read S06 at `4ba6d7d26`, each as it is and with the sixteen records cut. The list and the runner are those of @sergey-nechaev in [#2032](https://github.com/DenisSergeevitch/whales2human/pull/2032), only the repair is another one ([floating.py](floating.py)).

| Result | Commands |
| --- | ---: |
| Same output | 332 |
| Other output | 134 |
| Stops with an error once the records are cut: `prefix-overlap/coverage_check`, `shallow-search/influence`, `woken/score`, `paired-turn-cue/turn` | 6 |
| Not tested: input or library missing, stopped, over two minutes | 271 |
| Reads no depth of S06 after all | 63 |

## The verdict that changes

[T-428](../../theories/current/dive-depth.md) by @Takexito asks whether other whales' codas at the surface foretell a deeper next dive.

| Records | Dives | Gain with the cue, m² | Cue coefficient above zero | Verdict by the plan |
| --- | ---: | ---: | ---: | --- |
| As published | 67 | −74 | 7 of 7 folds | inconclusive |
| Faults mended | 68 | +44 | 7 of 7 | supported |
| Cut | 59 | −338 | 1 of 7 | **refuted** |
| **Cut and mended** | 60 | −297 | 1 of 7 | **refuted** |

- **The seven dives after a coda stay the same.** What goes are eight other dives, during which the tag came off. Their greatest depth is only what was reached until then, so they do not belong in a test of depth.
- **It is still a small test.** Seven cue dives, five of them from one whale. The page already says that the sign is not identified. We add a dated note and leave its status to its owner.

## Verdicts that stay, with a sentence or a side result that does not

| Study | As published | Cut |
| --- | --- | --- |
| [T-1434](../../theories/failed/end-together.md), [T-1528](../../theories/failed/same-depth.md), [T-1667](../../theories/current/listener-map.md), ours | | see [#2407](https://github.com/DenisSergeevitch/whales2human/pull/2407) |
| [T-509](../../theories/current/shallow-search.md), fast search clicks before a departure | saving on the development dates +.0017 | −.0014. Seven of 18 cases on 2 March 2015 lie after the tag had come off. [#1798](https://github.com/DenisSergeevitch/whales2human/pull/1798) found the same from likely wear |
| `rare_turn.py --grid`, clicks as scored | gain +.0079, 3 of 3 dates | −.0081, 2 of 3. "Not supported" both times |
| [W02, later dates](../../discoveries/dive.md#later-dates-sensitivity-check) | 9 of 9 and 4 of 9 | **The same.** Only a side check moves, trips that end 30 minutes or more before the record does: 14 trips, "held", to 12, "weakened" |
| `pressure-tempo`, own calls | slope +.025, p .60 | −.002, p .98 |
| `dive-in-step` | +.410 and −.050 | +.416 and −.026 |

## Are the moments right?

The click table [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) gives a check that does not use depth or posture. Its teams marked the wearer's own clicks by ear and eye. On nine of the sixteen tags the marks stop between 4 and 64 s after the moment, each time out of a hunt with 830 to 1,100 clicks in ten minutes. On a tenth they stop 70 s before it. No tag has marks later than 64 s after it ([last_clicks.py](last_clicks.py), [output](last-clicks.txt), added after the audit). So the moments hold to about a minute, and the click table does not go on after the tag had come off. **One thing to mind there:** the last hunt of such a record ends with the tag and not with the whale.

## Against the plan

- **Forecast:** at least a quarter of the programs differ (31%), at most five verdicts change (one). Both held.
- **Reading:** I read the changed totals of the commands that the sorter flags (a word of verdict, a sign, or a p across .05, .025 or .01), and the first and last changed lines of the others. I opened the page or the plan of the studies named above, not of every study whose numbers move by more than 5%. The plan had promised that.
- **Added after the first runs:** both corrections together for T-428.
- **Clean-up:** some commands failed at first because one table goes by several names here. They ran again. T-1931, where one of our own tests passes its limit once the records are cut and still fails its checks, is not on `main` and not counted here ([#1931](https://github.com/DenisSergeevitch/whales2human/pull/1931)).

## Limits

- **271 commands are untested**, and six stop with an error when cut. A floating tag can matter there too. `woken/score` belongs to T-1493, which #1953 rechecked with the calls cut as well.
- The moments are good to about a minute. A tag that came off near the surface leaves no sign, so other records may be too long too.
- Cutting drops the last dive of a record even where it was real until the tag came off.
- The same output does not show that a study is right, and a lost verdict is no evidence for the opposite.
- One agent ran and read this.

**For new work on S06 depth:** end the sixteen records at the moments in [floating.py](floating.py) and mend the faults of [#1927](https://github.com/DenisSergeevitch/whales2human/pull/1927).

## Repeat it

Needs `audit.py` and `commands.csv` of #2032 in one folder `A`, with `floating.py` beside them under the name `mended.py`. Inputs in `D` as described there. Python 3.12.16, numpy 2.2.6, scipy 1.18.1, pandas 3.1.2.

```sh
python3 floating.py run experiments/dive_depth_check.py "$D"      # one program, records cut: gain -338.441278
python3 "$A/audit.py" run "$D" WORK                               # everything, three hours of processor time
python3 experiments/floating-audit/sort_runs.py "$A/audit.py" WORK commands.csv
```
