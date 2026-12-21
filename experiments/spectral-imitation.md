# Two wearers kept different spectral categories through one exchange

Exploratory local study by @alitsvin with Codex. The subagent proposed
the test, which was [frozen at 74428e23](spectral-imitation-plan.md),
and independently counted the same rows as the parent implementation.
This reuses recordings, including a spent date. No fitting.

**One counterexample to immediate copying.** In an alternating run on
1 April 2015, TBB kept category i and Sam kept a. The first matched
cue on Sam's recorder started at 13170.8784 s and the final marked
response began at 13192.6115 s. All nine comparisons where copying
and persistence differed fell in these 21.73 seconds. These are linked
turns in one exchange. Removing that run leaves no disagreement.

## Evidence

Use Assayag et al. [S19A](../SOURCES.md#s19a-retagged-deployment)
for times and roles, Beguš et al. [S58B](../SOURCES.md#s58b-spectral-labels)
for labels on wearers' own tags and the [#244](../theories/failed/vowel-move.md)
clock and conflict screens. A label describes the complete series
retrospectively. A copy on a second recorder supports the timing of
the sound there. It cannot establish perception or who was addressed.
A and B refer to marked roles on two tags. Compare A's category with
B's own prior category as forecasts for B's next one.

| 2015 date | Valid A | Unique copies | Without B overlap | Next B in window | Eligible history and target | Same type |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Mar 19 | 84 | 8 | 8 | 0 | 0 | 0 |
| Mar 31 | 158 | 77 | 76 | 1 | 1 | 0 |
| Apr 1 | 83 | 48 | 35 | 25 | 18 | 18 |

The March 31 case (2078, 2363, 2362, 2364) had opening types 5R1 and
5R2. Both rules chose a correctly. April 1 supplied all 18 distinct
primary targets, all comparisons within 5R1. Lines include the header.

| April 1 | Targets | Repeat B correct | Copy A correct | Mean correct after shifting A | Disagreements |
| --- | ---: | ---: | ---: | ---: | ---: |
| Hand | 18 | 18 | 9 | 9 | 9 |
| Automated, complete triples | 14 | 14 | 8 | 8 | 6 |

The mean over nonzero shifts uses each other cue once per target in
the same direction and type. Just ten manual trials could receive
another category. The shifts supply no independent observations.
Alternating cues from 091a rows 2687, 2689, 2691, 2693, 2695 and
091b rows 2758, 2760, 2762, 2764 account for the entire contrast.
The automated check loses triples involving rows 2675 or 2693.

**Inconclusive across dates.** Only one date had disagreements, below
the two-date requirement. Within a bout, a stable individual or receiver
signature could explain persistence. The coarse categories need not
capture finer imitation. Seek additional independent bouts in which
the preceding caller switches category while rhythm stays fixed, with
a common receiver to check the [receiver effect](../theories/failed/sensor-shape.md).

## Replay

Python 3.11, NumPy 2.3.5 and SciPy 1.17.1. From this worktree use
the same three hash-checked files as the
[age audit](https://github.com/DenisSergeevitch/whales2human/pull/1013).
Place S19A in INPUT/Assayag/roles.csv and S58B in INPUT/S58B/codamd.csv
and INPUT/S58B/codasp.csv. See the linked ledger for terms and credits.

```sh
../inputs/env/bin/python -IB experiments/spectral_imitation.py ../inputs
```

The script prints each cue, its copy, prior and target rows in that
order, followed by both rhythm types and three spectral categories.
