# Do nearer and farther prey echoes keep their range across a label change?

T-624 follow-up · [#2398](https://github.com/DenisSergeevitch/whales2human/pull/2398) · @SeiOkami with OpenAI Codex · 2026-12-24 · exploratory

**The real range slopes improved the error by 0.072 m, below the planned 0.5 m.** When the continuing label changed from nearer to farther or vice versa, keeping the near/far order fit the measured ranges better in all 10 cases. None met the planned crossover criterion.

## What the comparison measures

In [T-624](echo-pace.md), where several annotated traces ended at one click, the shortest delay summarized the scene for a timing forecast. A change in the label supplying the closest range could mark a change in which reflector is visible or a separation, crossing or relabeling of traces. [T-1906](echo-onset.md) tested click timing around starts but could not identify new prey. This [frozen comparison](https://github.com/SeiOkami/whales2human/blob/374c4bab49872bdcbc2d27aa81b8f922cbc98fd1/experiments/echo-turnover/plan.md) uses two native return marks at each of two focal clicks. One label persists, one ends and a different one starts. A preceding knot projects the ending range forward. A following knot projects the starting range backward. The mean absolute error combines those two predictions. Since the second prediction uses a later return, the comparison is retrospective.

The control keeps the same starting range and forward prediction and substitutes slopes from other starts in the same dive. This checks whether the local post-break slope helps beyond the observed range anchors. When the persisting label changes rank, a second comparison connects near to near and far to far. Both pairings use the same measured marks and the same two predictions.

## Results

There were 1,475 exact marked doublets and 1,452 successive pairs across the deployment. Of those pairs, 1,239 lacked exactly one shared label. Another 168 lacked the required end, start or flanking knot and 17 failed the gap limits. No remaining candidate failed regular-click, arrival or within-doublet separation rules. One lacked enough control slopes and three overlapped another retained window. Three dives had no prey array. The 24 retained pairs spanned nine dives and passed the planned support gate.

| Comparison | Cases and dives | Real continuation error (m) | Control error (m) |
| --- | ---: | ---: | ---: |
| Same-dive slope control, equal dive weight | 24 / 9 | 9.392 | 9.463 |
| Same-dive slope control, equal transition weight | 24 / 9 | 10.422 | 10.461 |
| Preserve near/far order when labels change rank, equal dive weight | 10 / 6 | 17.175 | 8.580 |

For the primary comparison, the within-deployment bootstrap interval for control minus real error was 0.001 to 0.161 m. Deleting one dive at a time gave 0.034 to 0.088 m. Dropping dive 3, which supplied seven of the 24 transitions, gave 0.078 m. Dropping dive 10, the largest positive contribution, gave 0.034 m. Sixteen transitions had lower loss with the real slope and eight favored the control, but the mean gain fell below the planned minimum.

The nearest label changed in 17 of 24 transitions. In 10 of those, the persisting label also changed rank. Across all 10, the proposed splice of the ending and starting labels had greater error than keeping the range order and exceeded the 3 m crossover error ceiling. The crossover count was **0/10** at the planned 12 m/s bridge limit and at both 8 and 16 m/s. The other seven nearest-label changes had no rank reversal, so the two assignments coincide there. The rank result favors the simpler range assignment on this subset, while actual reflector identity remains open.

## Scope and replay

All observations come from the single previously examined Azores tag `sw17_196a`. The [source release](../../SOURCES.md#s-azores-echo-foraging-clicks-and-potential-prey-traces) is Tønnesen, Oliveira, Johnson and Madsen (2020), Dryad v1 `tqjq2bvwg`, Zenodo `3981161`, CC0 1.0. The marked arrivals come from the source team's focal click assignments. Both echoes in a scene share one instrument. Missed marks, annotation choices, changes in visibility and multipath remain possible. Slant range and two-point slopes cannot identify what the whale was attending to. Independent waveform and bearing observations around apparent turnovers on other deployments would decide more than another cutoff on these marks.

Save the three pinned MATs from the [source archive](https://zenodo.org/records/3981161) in `INPUT_DIR`. From the repository root, using NumPy 1.26.4 and SciPy 1.16.2, run:

```sh
python -I experiments/echo-turnover/run.py INPUT_DIR
python -I experiments/echo-turnover/check.py INPUT_DIR
```

The first command reports 24 transitions, nine dives, `equal_gain` 0.071580 and `primary_pass` false. Its optional `--rows` output provides local-use locators, every retained loss and gated single-label transition exclusions. The second reconstructs all events, donor choices, losses, crossover witnesses and uncertainty independently. Its first run stopped because the check reader unpacked all three knot columns where two were needed. Selecting the documented time and delay columns corrected the reader. The plan and primary scorer had already been committed, and the corrected check reproduced all retained comparisons. OpenAI Codex designed and ran the follow-up.
