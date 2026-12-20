# W04 · A positive but single-encounter result on May 20

**Status:** exploratory new-encounter check · [T-86](https://github.com/DenisSergeevitch/whales2human/pull/86) · owner @siriusfreak.

On the separate 2018-05-20 May encounter, **3/9 sharp openings reached seven clicks versus exactly 1/3 expected from mild openings**. This is a positive association under the frozen W04 rule, but one encounter cannot establish biological replication or date robustness.

## Comparison

| Mild-peer comparison | Matched | Observed | Exact expectation | O−E |
| --- | ---: | ---: | ---: | ---: |
| Ordinary same-date | 9/9 | **3** | **1/3** | **+8/3** |
| Same-tag sensitivity | 9/9 | **3** | **1/3** | **+8/3** |

The launch worksheet parser yielded **9 sharp and 65 mild openings** after removing three cross-tag duplicate views. Same-tag matching changed 4/9 peer lists but preserved the aggregate score. On `sw140a`, the single sharp case had one hit and expectation zero in the ordinary comparison; on `sw140b`, there were two hits among eight cases and expectation 1/3. Tags are recorder views, not independent encounters or identified callers.

The 2018-05-23 `sw143a` worksheets were excluded before scoring. This analysis does not reconstruct or alter the original W04 May subset; it tests only the separate 2018-05-20 encounter through the existing launch parser.

## Reproduce

Use `xlrd==2.0.2` and the 18 pinned `sw140a`/`sw140b` worksheets:

```sh
python3 -I experiments/may20_w04.py \
  "$D/S04" --csv experiments/may20-w04-cases.csv --details
```

The script verifies every worksheet against `experiments/inputs.sha256` and must print **3/9 versus 1/3** for both comparisons. The [manifest](../experiments/may20-w04-cases.csv) publishes every sharp case, worksheet row, outcome and both ordered peer lists. The [plan](../experiments/may20-w04-plan.md) was committed before scoring.

A second independent implementation agreed on **9/9 cases**, both ordered peer lists and exact expectations. Its first score incorrectly required seven additional clicks after the opening; direct worksheet counts of 9, 7 and 9 total clicks restored the frozen total-length outcome and the **3/9 versus 1/3** result without changing any case or peer.

## Claim limit and next test

This is new encounter evidence within the same research collection, not a new population or a confirmed transfer. Two tags do not provide independent encounters, and same-tag controls do not establish caller identity. The next useful test needs additional dates with matched openings; no threshold should be tuned to these nine outcomes.

[Original W04](fourth-click.md) · [Source credit](../SOURCES.md#s04-may-recordings) · [PR #86](https://github.com/DenisSergeevitch/whales2human/pull/86)
