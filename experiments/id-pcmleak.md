# The other 131 mono files do not join previously separate #2141 blocks

[Plan](id-pcmleak-plan.md) · [Thresholds](id-pcmleak-summary.csv) · [Folds](id-pcmleak-folds.csv) · [Pair changes](id-pcmleak-changes.csv) · [Bridge paths](id-pcmleak-bridges.csv)

At the broadest tested threshold, 35 additional crops share a
component with 45 labelled crops. Yet the partition of the 231
labelled files after including all 362 remains exactly #2141.
No earlier training clip connects to a query date. No retained
training clip connects to a hidden historical name. This covers
all 144 natural and 305 masked #2221 trials. No refit was needed.

| Minimum exact samples | All edges | Labelled components before / after projection | Labelled pairs split vs #2141 | Extra training occurrences if replacing #2141 |
|---|---:|---:|---:|---:|
| 1,102 |116|172 / 172|0|0|
| 2,205 |114|173 / 173|2|3|
| 4,096 |109|174 / 174|4|10|

The 2,205 partition agrees exactly with [#2144](../../research-id-sharedmarks/experiments/id-sharedmarks.md).
Dropping 66/77 at that threshold would let 77 re-enter three 5727
masks. Also dropping 126/145 at 4,096 would additionally return 97
and 126 in three 5561 masks and 145 in one 5703 mask. These losses
arise from raising the minimum. No new information from additional
crops justifies removing the existing #2141 protection.

Across 119 threshold checks a path via another crop can join up to
three labelled pairs that are otherwise disconnected **at the same
higher threshold**. The only cases involve 98/129 via 114 on Jan 23,
or 227/228 and 228/251 via 247 on Feb 3. Every pair already belonged
to a common #2141 component. These maxima cover the distinct exact
run lengths. Shorter fragments, processed audio and common background
without exact sample reuse remain untested. The historical labels
come only from the original catalogue panel.

## Replay

Python 3.11. Use [pcmchallenge](../../research-id-pcmchallenge/experiments/id-pcmchallenge.md)
at 557c2bbce and [runoff](../../research-id-runoff/experiments/id-runoffmask.md)
at 72e6cb5dc with id-pcmfolds-edges.csv and id-sharedmarks-anchors.csv
under ../inputs. No external data lookup or model fit.

```sh
PYTHON=python3 sh experiments/id-pcmleak-run.sh | cmp - experiments/id-pcmleak-results.txt
git diff --exit-code -- 'experiments/id-pcmleak-*.csv'
```
