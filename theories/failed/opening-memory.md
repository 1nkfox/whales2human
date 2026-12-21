# T-684 · Which of two lengths comes back?

**Repeating the latest length won.** Across 61 annotated returns, using
another voice's opening cost 1.475 clicks of mean absolute error versus
1.361 for repetition. This retires one rule for [shared rhythm](../current/shared-rhythm.md).
Unlike [latest gap](latest-gap.md), the target is how many clicks B makes.

[Plan](../../experiments/opening-memory-plan.md) at bf2146ce. At A's second
click we chose between B's two most recent different lengths by which
opening interval was nearer A's. B immediately preceded A. We scored
only immediate B returns starting 0.1 to 5 seconds after that click.
Both B starts had to fall within 30 seconds before A and finish before A.
No fitted parameters. The exact recording and two prior calls provide local
context. A shared bout rhythm could explain a match.

## Reproduce

Use the [S01 download](../../experiments/README.md#start-with-one-file)
from Sharma et al. (2024), Project CETI and the Dominica Sperm Whale Project
([credits, pinned revision and terms](../../SOURCES.md#s01-dominica-dialogues)).
No data redistributed. With D set there, run

```sh
python3 -I experiments/opening_memory.py "$D/S01/sperm-whale-dialogues.csv"
```

[Script](../../experiments/opening_memory.py) checks the hash and prints every
case as tag, four CSV lines (header 1, older B, latest B, A, returning B),
then older, latest, forecast and actual counts. No manual decisions.
Lines 3136–3139 predict ten when nine repeats. Lines 3130–3133 correctly
recover nine instead of eight. Switching changed 33 predictions, helping
15 and hurting 16 with two equal losses. Codex also rescored the printed
locators separately in PowerShell against the CSV and recovered 90 vs 83.
The script checks each choice again using the midpoint inequality.

| Development date | Tag | Returns | Cue error sum | Repeat | Average of two | Rotated cue |
|---|---|---:|---:|---:|---:|---:|
| 2014-04-16 | 106a | 7 | 9 | 9 | 7.5 | 7 |
| 2014-04-24 | 114b | 0 | – | – | – | – |
| 2014-04-29 | 119a | 1 | 0 | 0 | 1 | 0 |
| 2015-03-02 | 061b | 42 | 71 | 67 | 73 | 67 |
| 2015-03-19 | 078a | 4 | 4 | 1 | 3.5 | 4 |
| 2015-03-26 | 085a | 3 | 1 | 1 | 2 | 2 |
| 2015-03-31 | 090a | 4 | 5 | 5 | 5 | 5 |
| Total | | 61 | 90 | 83 | 92 | 85 |

Rotating openings one scored case within date in REC/time order preserves
their distribution but can cross bouts and leaves the singleton unchanged.
It is a placebo only. Omitting each scoring date gives excess error of
0.070–0.158 clicks per return (3/19 without March 2). Cases share calls.
Six dates cannot support a precise population estimate.

Of 2,491 entries in 103 REC groups on one tag per development date,
953 lacked a switch, 161 lacked history, six lacked a needed interval,
594 had unfinished B history and 637 repeated a length. Eight had no
next entry, 25 started too early, 12 too late and 34 had another role
next. No tied-start exclusions. The initial interval assertion stopped
before scoring. Single clicks now stay in sequence and cannot supply gaps.
Spent dates were excluded.

**Post hoc check.** Requiring the return to start over 100 ms after A's
annotated end saved six clicks across 48 cases (five saved on March 2).
The other 13 cost 13. This reversal conditions on future duration and
return time. It cannot rescue the second-click forecast.

Roles come from annotations within REC. The timing margin exceeds CSV
rounding but cannot exclude echoes, competing clicks, propagation delay
or preparation already underway. Partial annotations cannot establish
silence, identity, exposure or movement. On fresh paired tags, independently
localize both voices and test a forecast issued at a detectable call end
against repetition with both animals' prior movement and pace recorded.
