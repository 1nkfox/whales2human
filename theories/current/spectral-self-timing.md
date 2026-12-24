# T-2682 · Does spectral class predict the wearer's next coda timing?

**Evidence gap.** The manual S58B spectral class was not scored against same-wearer latency because the frozen minimum sample was not reached. No effect or null claim is made.

## Question

Does the tag wearer's own manual *a/i* class predict the time to that same wearer's next annotated coda, after matching on current click count and coda type, coda duration, and recent same-wearer pace? This is a caller-state timing question. It does not test a message or identify a listener.

## Sample under the frozen rules

The pinned S19A/S58B join yielded 1,142 focal labelled rows before timing and overlap screens. After requiring a valid coda end, a completed same-wearer predecessor within 30 seconds, and no overlap with an annotated other-role coda, 527 triggers remained (365 *a*, 162 *i*). Their next same-wearer coda was annotated within ten seconds for 266 triggers (185 *a*, 81 *i*); 186 were censored by an intervening other-role coda, 73 had no next mark, and two had an ambiguous same-wearer target.

Matching within date, tag, recording, click count and coda type, with duration and prior-pace ratios within 1.2, produced 16 non-reusing pairs across four dates. No pair shared a next wearer coda. Pair counts were 1 (2014-04-16), 3 (2014-04-29), 4 (2015-03-26), and 8 (2015-03-31).

The frozen requirements were at least 30 pairs, six dates, and five pairs on each scored date. This sample meets none of those conditions. The scorer therefore does not calculate an effect, interval, or p-value.

## Interpretation and next step

This reuses dates and labels used in T-58, T-445, T-189, and T-2662; it is not independent biological replication. The next step is more labelled encounters with same-wearer histories and adequate annotated coverage, followed by a new power calculation before scoring. The same-wearer result would help distinguish a persistent caller-state association from the separate other-role latency question in [T-2662](https://github.com/DenisSergeevitch/whales2human/pull/2662), but neither result would establish a social signal.

## Reproduction and limits

The [scorer and independent check](../../experiments/spectral-self-timing/README.md) use only pinned source tables and emit aggregate counts. The next same-wearer coda is an annotation, not necessarily a complete account of emitted calls. An absent mark is not silence. Separate source-table terms remain unclear; this PR includes no source rows, spectra, recordings, or local paths.
