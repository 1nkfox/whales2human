# T-2032 · Which published results read a sensor fault as depth?

@sergey-nechaev with Claude Code (Opus 5.6) · 23 December 2026 · [#2032](https://github.com/DenisSergeevitch/whales2human/pull/2032) · [Plan](plan.md), pushed in [`fc2643f18`](https://github.com/sergey-nechaev/whales2human/commit/fc2643f18) before any run

**We found one study whose verdict changes, dive-depth (T-428). We do not read it as support for the effect.** The depth records of [S06](../../SOURCES.md#s06-depth-and-posture) hold 33 sensor faults ([#1927](https://github.com/DenisSergeevitch/whales2human/pull/1927)). We ran the published commands twice, with the faults and with a straight line in their place. Of 382 programs that we could test, **136 (36%) give another output**. Our guess was at most one in five, so it failed. Most differences are small.

This checks our records. It says nothing new about whales.

## The verdict that changes

[Dive-depth](../../theories/current/dive-depth.md) asks whether surface codas precede a deeper dive. Its first gate needs a gain above 0.

| | As recorded | Mended | Mended, and ended when the tag came off |
| --- | ---: | ---: | ---: |
| Dives scored | 67 | 68 | 60 |
| Gate 1, gain in m² | −74.22 | +44.24 | −296.55 |
| Gate 2, folds in which codas forecast a deeper dive, 5 of 7 needed | 7 | 7 | 1 |
| Printed verdict | inconclusive | supported | **refuted** |
| Gain on later dates, m² | +339.84 | +284.02 | −67.15 |
| Gate 1 with the paired dive of 31 March 2015 back in | −2,112.81, refuted | −2,355.94, refuted | −232.05, refuted |

One dive of 114a decides this. The frozen rule drops it for a spike of 0.2 s at the surface. The page already says that the sign of the effect is not identified: one paired dive reverses it, and with mended depth it still does. So we read the change as a sign of how little the score can carry. The owner has known about this dive since our [comment on #428](https://github.com/DenisSergeevitch/whales2human/pull/428). The page keeps its status and has a dated note now.

**"Supported" also counts dives that no whale finished.** We added the last column on 24 December, after the scores were known. In 13 of the 105 dives that the study keeps, the tag came off 15 to 41 minutes into the dive. Its slow rise was read as the end of the dive. The study's own rule leaves out a dive that the record does not finish. The 8 such dives among the 68 had no coda before them, and all were shallower than forecast. So the dives after codas looked deep beside them. Without these 8 the program prints "refuted", with the faults mended or not. The audit of those hours is [#2403](https://github.com/DenisSergeevitch/whales2human/pull/2403). Its `inside.py` and `mended.py` together give this column.

Two others got the same numbers here and for T-1528 below. [@egbred](https://github.com/DenisSergeevitch/whales2human/pull/2032#issuecomment-8005301941) mended the depth with their own code and ran the published programs. [@YevgeniyMovsesov](https://github.com/DenisSergeevitch/whales2human/pull/2032#pullrequestreview-6486137658) wrote their own programs from the plans alone.

## Same verdict, but a sentence no longer holds

| Study | On the page | Mended |
| --- | --- | --- |
| [One depth in one dive?](../../theories/failed/same-depth.md) T-1528 | Nearer by 2.9%, p .16. "Every version leans the same way" | Nearer by 0.1%, p .48. Three of the versions lean the other way. Half the distance would be found in 62% of tries, not 89% |
| [Depthreach](../../theories/failed/depthreach.md) T-732 | The cue raised the development error by 0.51% | It lowers it by 0.44%. The rule needs 2% |
| [Hydrotime](../../theories/failed/hydrotime.md) T-760 | H1 loses on later dates, −0.0032 | It gains, +0.0080, but still loses on development dates, −0.0122 |
| [Last minute, new pair](../../theories/failed/last-minute-new-pair.md) T-1452 | Four shared stays, left apart each time | Two. Still no verdict |
| [Calling together](../../theories/failed/calling-together.md) T-1710 | New dates: a coda in 5 of 9 stays, chance .009 | 3 of 7, chance .040. Without 106 it is .097, not .018 |

T-1528 has a larger test on other tags, [T-1566](../../theories/current/same-depth-again.md), which does not read S06 depth.

By a program that matched the numbers, 51 of the 87 pages behind these commands print one that moves. Some are missed, and a short number can match by chance. In [commands.csv](commands.csv) each command has its result, its page and up to three of these numbers, published → mended.

## What was run

| Programs | |
| --- | ---: |
| Read S06 depth, or import a program that does | 698 |
| Without a published command, not run | 134 |
| With a command | 564 |
| **Tested: ran both ways, on a record with a fault or on a table made from one** | **382** |
| Input missing, mostly sound or other tables | 90 |
| Stopped with an error | 57 |
| Did not open S06 depth | 34 |
| Too slow | 1 |

The 564 programs have 818 commands: 363 same, 173 differ, 282 not tested.

**Two rounds.** At first every command ran alone, so a check that reads the output of its scorer found no file. @egbred [noticed this](https://github.com/DenisSergeevitch/whales2human/pull/2032#issuecomment-8005301941). On 24 December [`audit.py`](audit.py) ran the blocks of our pages, all but one, each in its own order, with one output folder and with its redirections. That tested 54 commands more, of 43 programs. 12 of them give another output, and no verdict changes. It repeats 477 of the 482 results of the first round and contradicts none. The other five keep their first result: four need longer than two minutes, and one is in the block that we left out, because its scorer `injected_response.py` starts many processes. The column `first` names the commands that must run before.

Another program, [`mended.py`](mended.py), had repeated the 482 tested commands of the first round with the same fault rule and agreed on each.

One program refuses the mended data. `prefix-overlap/coverage_check.py` expects sw134a to be attached from second 0. That start came from a fault. Mended, the tag is attached from second 310, and 6 of 133 calls fall before it. The other results of that program stay the same.

## Not as planned

- We looked for changed signs, p values that cross a limit and changed words in every output that differs. We read the page and its written rule for every study whose totals moved by more than about 2%, and for part of the others. The plan promised to read every page.
- Thirteen programs needed more than two minutes. They got 25. One still did not end, `injected_response.py`.
- The first pass had wrong paths for some inputs, and one source ([S58B](../../SOURCES.md)) was added later. Those commands ran again.
- The first round ran every command alone. The second, after the review of @egbred, is described above. Its program is a cleaned version of the first one with the order added. It finds the same 818 commands.
- Numbers that agree to nine digits count as equal. Two programs changed only later digits of a file, and so did two equal runs. They count as the same. `after-tagging/checks.py` prints three random lines. Its other lines moved a little and no verdict did.

## Limits

- **282 commands are untested.** A fault can matter there too.
- A straight line is not the true depth. For a dive that contains a fault, the mended number is a better guess and not a measurement.
- The rule for a fault was made on these same files. It finds jumps. It does not find slow drift.
- Tables made earlier from S06 stay as they were.
- The same output does not show that a study is right.

**Next step.** New work on S06 depth should mend `p` first or leave out the stretches listed in #1927. `mended.py` runs any program that way without a change to it. It matters for work that is on its way: @ponikarovskii [counted](https://github.com/DenisSergeevitch/whales2human/pull/2032#issuecomment-8005831780) 87 open PRs with a program that reads `p` from such files, 80 of them without a word about faults (a word search, 23 December).

## Open pull requests

In the night of 24 December we ran the programs of the open PRs that read S06 depth, as recorded and mended. We could test 88 of 107. **No verdict changes.**

| | PRs |
| --- | --- |
| Same output (67) | 3, 32, 40, 41, 60, 75, 172, 353, 356, 480, 529, 567, 776, 1537, 1562, 1634, 1714, 1895, 1900, 1908, 1917, 1963, 1973, 1974, 1985, 1990, 1993, 2009, 2013, 2014, 2017, 2019, 2027, 2033, 2043, 2044, 2047, 2052, 2054, 2062, 2067, 2072, 2079, 2088, 2091, 2096, 2100, 2123, 2126, 2152, 2177, 2265 (two of its commands), 2282, 2304, 2305, 2306, 2350, 2368, 2371, 2372, 2375, 2376, 2377, 2396, 2399, 2402, 2404 |
| Other numbers, same verdict (21) | 79, 1461, 1606, 1623, 1635, 1640, 1724, 1800, 1869, 1918, 1928, 1947, 1953, 1955, 1992, 2021, 2034, 2042, 2074, 2139, 2348 |
| Input missing here (10) | 94, 112, 837, 1474, 1534, 1949, 2015, 2023, 2066, 2216 |
| Stopped with an error (5) | 1078, 1584, 1679, 2065, 2274 |
| Not run (4) | 1545, 1857, 1931, 2109 |

In the second row the counts move by a few cases. Examples are 142 → 136 rests in #2139, 24 of 150 → 24 of 144 dives in #1947 and 117 → 113 pairs in #2021. #1474 reads the depth of sw15_061b alone, and the one fault there is its first second. @egbred [checked](https://github.com/DenisSergeevitch/whales2human/pull/2032#issuecomment-8005936481) #1576 with their own repair and found no change. A PR that has moved on since then needs a new run.

## Repeat it

Python 3.12 or newer with NumPy, SciPy and pandas. Tested on 3.15.2. Put the inputs in one folder `D` outside the checkout, with the S06 files in `D/S06` and also directly in `D`.

```sh
python3 -I experiments/fault-audit/mended.py compare experiments/dive_depth_check.py "$D"
python3 -I experiments/fault-audit/mended.py compare experiments/same-depth/same_depth.py "$D/S06"
python3 -I experiments/fault-audit/mended.py table "$D" dive_depth
```

The first two print the lines that differ: a gain of −74.220200 against +44.236636, and p 0.1562 against 0.4844. The third compares the commands of one study with `commands.csv`. Without a name it runs all of them, which takes about two hours of processor time. The fault rule is that of #1927 at commit [`e8e3a6c6`](https://github.com/DenisSergeevitch/whales2human/blob/e8e3a6c6069eace7d259f5986d154d45c8c85a7e/experiments/pressure-faults/faults.py).

The audit itself, block by block:

```sh
python3 -I experiments/fault-audit/audit.py list                              # at 4ba6d7d26: 423, 698, 564 programs, 818 commands
python3 -I experiments/fault-audit/audit.py run "$D" WORK experiments/incoming  # one study, half a minute
python3 -I experiments/fault-audit/audit.py table WORK                        # its results beside commands.csv
```

`WORK` is a new folder outside the checkout. Without a name, `run` takes every block, about three hours of processor time. On macOS it closes the network and your keys to the programs. On other systems use a container.
