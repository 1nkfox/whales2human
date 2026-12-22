# Nearby calls match the pulse contour as well as the linked calls

T-1424 · @alitsvin with Codex · [Plan 49f785032](id-retag-plan.md) · [Code](id_retag.py)

**Retire this rule for matching events.** Mean correlation across tags
was 0.1602 for the timing links and 0.2039 after exchanging two nearby
calls on the second tag, weighting dates equally. The gain of −0.0437
missed the planned +0.10 threshold and stayed negative after removing
any date. Four reused dates cannot establish that the sounds lack a
common pulse pattern.

## What changes inside one coda?

[#71](../theories/current/voice-marker.md) and
[#1247](https://github.com/DenisSergeevitch/whales2human/pull/1247)
used typical inter-pulse intervals (IPIs) to assess wearer labels.
[#768](../theories/current/pulse-portability.md) compared split medians
and relative pulse decisions. Here we remove each coda's mean on each
tag. We ask whether the same clicks sit above and below that mean on
both receivers more often than a nearby substitute would suggest.

Use Assayag, Gero, Paradise and Diamant's [S19A](../SOURCES.md#s19a-retagged-deployment)
table from Dominica Sperm Whale Project recordings. Of 3,933 rows, 3,863
had at least four clicks and complete positive gaps. The [#768 helper](pulse_portability.py)
found 308 unique reciprocal links by count and gaps within 2 ms. Nearby
clock support retained 305. In 140 exactly one view had Focal credit.
Both views had complete positive finite IPIs excluding 65535 on 139 links.
Of these, 131 had another link with the same directed tag pair, same
click count and starts within 60 seconds on both tags. Greedy matching
by the larger start separation used 118 links once each in 59 swaps.

For each swap, average the two cross-tag Pearson correlations before
and after exchanging the uncredited views. Give constant vectors zero
similarity (3 of 236 views). No linked pair had identical raw IPI vectors.
The last column drops that date from the mean difference.

| Date | Swaps | Linked | Swapped | Gain | Wins / ties / losses | Omit gain |
|---|---:|---:|---:|---:|---:|---:|
| 2014-04-29 |9|0.14385|0.26261|−0.11876|4 / 0 / 5|−0.01873|
| 2015-03-19 |2|0.35548|0.35538|+0.00010|1 / 0 / 1|−0.05836|
| 2015-03-31 |33|0.00201|−0.04618|+0.04819|21 / 0 / 12|−0.07438|
| 2015-04-01 |15|0.13946|0.24396|−0.10450|7 / 0 / 8|−0.02349|

The linked calls won 33/59 swaps but lost more in magnitude. For example,
on March 31, links 2137/2422 and 2139/2424 lost 0.8064 to their swap
(CSV header is line 1). The small March 19 sample gets equal date weight.
Pooling swaps also gives a negative difference.

| Transformation | Linked, equal dates | Swapped, equal dates | Gain | Pooled gain |
|---|---:|---:|---:|---:|
| Raw |0.16020|0.20394|−0.04374|−0.01773|
| Within-coda midranks |0.14361|0.22305|−0.07944|−0.01893|
| #768 rounded grid |0.16020|0.20394|−0.04374|−0.01773|

The links are inferred from timing. Nearby calls may share rhythm,
position trends, propagation and annotation errors. Swaps still share
deployments. [#748](../theories/current/caller-audio.md) found unreliable
non-wearer pulse values. Focal credit only fixes the comparison direction.
This test establishes neither the emitter nor hearing. The next check
needs blind pulse picks on synchronized waveforms with independently
localized sources on new dates.

## Replay

From the repository root with Python 3.8 or later and the pinned
S19A CSV outside the repository, run

```sh
python3 -IB experiments/id_retag.py ../inputs/retag.csv
python3 -IB experiments/id_retag.py ../inputs/retag.csv --details
```

The standard-library replay verifies the input digest. Details include
line numbers in credited, uncredited order for each of the two links.
A separate NumPy corrcoef calculation from raw CSV cells on the selected
swaps reproduced all four daily gains to within 1e-12.
