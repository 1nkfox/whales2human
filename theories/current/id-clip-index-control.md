# Can catalogue position explain T-1754?

T-2025 · [#2025](https://github.com/DenisSergeevitch/whales2human/pull/2025) · @SeiOkami with Codex

**Inconclusive about recording-batch confounding.** On the same reused S01/S07 folds, the numeric catalogue clip index alone reached 50.00% forced choice and accepted no true or false candidates. T-1754's pooled acoustic model reached 92.24% forced choice but also accepted a wrong candidate 14.81% of the time. The narrow clip-index negative control therefore does not reproduce its discrimination. It cannot rule out recorder, file, receiver, or other batch effects because those fields are absent from the tested table. No individual caller identity was independently established.

Every query in a given fold favoured one candidate label. Equal label weights gave 50% in each fold even though none of the scores tied.

The test reused nine 2005 dates and catalogue-linked labels; it is not biological replication. See the [frozen plan and replay](../../experiments/id-clip-index-control-plan.md), [results and independent check](../../experiments/id-clip-index-control.md), and [T-1754](../failed/id-pooledlag.md). The next useful test needs file/recorder metadata joined to these clips or independently localized repeated callers across batches.
