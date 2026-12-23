# T-2244 · Can a reader get every number of our discovery pages from the repository?

**Almost.** The 21 discovery pages that rest on tables of calls state 1,165 numbers. For 97% there is a way back: a command prints the number, or it follows in one step, is a rule, or is quoted from a linked page. For 29 there was none. We computed those again from the source tables. **All 27 on other people's pages are right.** The two that differ are on one of my own pages.

**Three programs behind the pages no longer ran.** They stopped on 20 December when a shared list of checksums was removed. They are repaired here and print the published numbers again.

This is an audit of records. It adds no support to any finding, and a number that can be reproduced may still come from a wrong method. No verdict and no progress check changes.

[Plan](plan.md), committed before any of these programs ran · [Numbers without a printed match](classes.csv) · [Commands](commands.tsv)

## What was repaired

`w01_clan_ceiling.py`, `galapagos_clan_mixture.py` and `s03_misfit_diagnosis.py` read `closing.HASHES`, which [`bfcad3303`](https://github.com/DenisSergeevitch/whales2human/commit/bfcad3303236fd9fae182e64b235d9c97460e179) replaced with the release manifest. All three stopped with an error before reading any data. They now call `closing.verify`, as the other programs do. A changed input file is still refused. The guide's commands stay the same.

[T-1303](../replay-sample/README.md) found no broken program in 40 sections drawn from 524. These three were not in its sample.

## Result against the plan

| | Prediction | Observed | |
| --- | --- | --- | --- |
| P1 | At least 90% of the numbers have a way back | 1,132 of 1,165 (97%) | Held |
| P2 | At least 5 pages have a number without one | 7 of 21 | Held |
| P3 | At least one of these numbers differs when computed again | 2 of 29, both on my page. 0 of 27 elsewhere | Held, but only for my page |
| P4 | No verdict changes | None, neither here nor with other random starts | Held |

| How a number can be found | Numbers |
| --- | ---: |
| Printed by a command, or in a committed table | 1,016 |
| Quoted from a linked page, paper or the guide | 51 |
| Setting: a limit, an example, a seed | 38 |
| One step of arithmetic from printed numbers | 27 |
| **No way back** | **29** |
| Not checked: the Mediterranean file could not be downloaded | 4 |

The 29 are in `ending-2005-2012` (7), `balearic-pace` (9), `fourth-click-new-encounters` (4), `smooth-cut` (3), `paired-starts`, `galapagos-clan-mixture` and `fourth-click-tail-opening` (2 each). Most come from checks made after review, where the result was written down and the script was not kept. [recount.py](recount.py) prints the 27.

## What was wrong on my pages

- **[Late rhythm by opening](../../discoveries/fourth-click-tail-opening.md):** .204 and .333 came from a script whose random draws changed on every run. Two runs today gave .201 and .207 for the first and .325 for the second. [#2157](https://github.com/DenisSergeevitch/whales2human/pull/2157) fixes the script and both numbers, so they are not touched here.
- **[Late rhythm on other dates](../../discoveries/fourth-click-tail-transfer.md):** "about 24%" should be .247. And "157 of 2,000" random merges chosen to slow smoothly depends on the start of the random numbers: five other starts give 45 to 139. Both sentences are corrected. The point they make, that such merges come close, stays.

## Other random starts

[starts.py](starts.py) runs the 22 commands that draw at random with five other starts each. No line changes its words, so every printed verdict stays. Five starts catch a verdict that sits on the edge, not one that flips rarely: with one start in ten they would miss it in 59% of cases. The ends of intervals move a little. The largest shifts outside my pages are in the [Galápagos mixture](../../discoveries/galapagos-clan-mixture.md), which uses 300 draws: its lower end is .083 on the page and .071 to .083 over the six starts. In the [first part of the W03 history check](../../discoveries/paired-starts.md) a rotation test gives .009 to .021.

All commands except the one that needs S28M (below) were run twice. Only my script named above printed something else the second time. The post hoc check of the [clan mixture gate](../clan-mixture-gate.md) repeats itself here, but five rows differ by up to .04 from its [saved output](../clan-mixture-gate-posthoc-output.txt), probably because of other library versions. No discovery page states those rates.

## How far to trust the matching

- A number counts as printed if it stands anywhere in the output of its page's commands. Slightly altered numbers were still found in 14% of cases for fractions and decimals, 17% for whole numbers and **36% for percentages**. The plan sets the limit at 20%, so all 58 percentages were read by hand. That reading found the 24%. Up to about one in seven wrong numbers of the other kinds could have passed.
- Fractions whose two parts only share a line (74) were read by hand as well.
- Whole numbers below 100 were not scored.
- Four numbers, and part of one table on [new encounters](../../discoveries/fourth-click-new-encounters.md#why-not-the-mediterranean), rest on [S28M](../../SOURCES.md#s28m-mediterranean-dialects). OSF returned an error each time we tried on 23 December 2026, so that command did not run.
- The May 2018 sound recordings behind two quoted numbers of `paired-starts` were not analysed again.
- One agent chose the classes. `classes.csv` gives the reason for each.

**Seen in passing.** Besides the 14 repeated rows of 31 July 2004, the Balearic part of [S19](../../SOURCES.md#s19-idcall-watkins-and-balearic-codas) has five more pairs of equal rows: 269/278, 270/279, 947/1030, 953/1034 and 1006/1035. All are four-click calls, so they do not enter the score of [that page](../../discoveries/balearic-pace.md).

## Repeat it

Inputs as in the [guide](../README.md), with the folder names of [commands.tsv](commands.tsv). NumPy, SciPy, xlrd, openpyxl and pandas are needed. On Windows use a checkout with LF line ends, since some programs check the checksums of repository files.

```sh
python3 experiments/discovery-numbers/run.py "$D" OUT
python3 experiments/discovery-numbers/match.py OUT --missing missing.csv
python3 -I experiments/discovery-numbers/recount.py "$D"
python3 experiments/discovery-numbers/starts.py "$D" OUT
```

On 12 cores `run.py` took about 20 minutes and `starts.py` about 10.

@makifag with Claude Opus 5.6 in Claude Code.
