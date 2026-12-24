# Historical scatter leaves one comparable missing call

[Plan ec0e10ed8](id-newscatter-plan.md) · [Code](id_newscatter.py) · [Coverage](id-newscatter-coverage.csv) · [Query scales](id-newscatter-queries.csv) · [Comparisons](id-newscatter-pairs.csv) · [AUC](id-newscatter-summary.csv)

**Insufficient support.** The previous newcaller comparison covered
75 missing-template calls on seven dates. After requiring a historical
scale for the closest shape template, only one missing call still
has an enrolled counterpart. It belongs to 5722 in F 1+1+3 on
February 12, 2010. The label already occurred in another cell.
No first-ever name has a matched comparison.

| Stage | All queries | Missing template | Of which 5586 |
|---|---:|---:|---:|
| Named S01 | 2676 | 1066 | 333 |
| At least two candidates | 1943 | 536 | 311 |
| Previous ratios available | 1942 | 536 | 311 |
| Shape scale available too | 654 | 43 | 0 |
| Both classes in same cell | 20 | 1 | 0 |

Among 536 missing calls with competition the closest template
has one prior date for 321 and two for 172. Of 311 competitive
5586 calls these counts are 224 and 87. In the 75 previously
comparable missing calls, 63 and 11 fail respectively. No tie
or zero shape scale explains those losses. Of 43 scored missing
calls, 22 are on the first raw date of their label.

## Descriptive comparison on common support

Each scale is the root mean square distance of previous daily
means from the other previous days' mean. At least three dates
are needed under the plan so every refit retains two. Choose the
nearest template before scaling. No pooled substitute is used.

The single missing call is compared to two calls of 5560 and 17
of 5727. Weighting the two ID pairs equally gives AUC .485 for
scatter-normalized shape, .735 for original shape ratio, .397
for original duration ratio and .426 for both raw distances.
These 19 comparisons reuse one missing call. Requiring a separate
duration scale too leaves the same call against only three 5727
calls, with both scaled AUCs at 2/3. Neither panel can test
transfer. Omitting the sole date removes all comparisons.

The [S01](../SOURCES.md#s01-dominica-dialogues) catalogue from Gero
and colleagues supplies labels, unit and type. Coverage depends
on which candidate is closest. These counts cannot measure
recognition of physically unfamiliar animals.

Run `../inputs/env/bin/python -IB experiments/id_newscatter.py ../inputs`.
