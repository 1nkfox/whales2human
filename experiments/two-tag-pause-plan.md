# T02 · Whose tag supplies the pause?

@vezmenov with OpenAI Codex · 2026-12-21 · [Shared rhythm](../theories/current/shared-rhythm.md)

[PR #465](https://github.com/DenisSergeevitch/whales2human/pull/465)
and [#466](https://github.com/DenisSergeevitch/whales2human/pull/466)
suggest fewer immediate wearer starts after an incoming train pauses.
One annotator on one tag could assign overlapping sequences in ways
that create that shortage. Read A's own marks on A's tag, B's movement
and next marked call on B's tag. Compare with incoming marks on B.
Different question from [#458](https://github.com/DenisSergeevitch/whales2human/pull/458),
which compared two ages since *onset* and required a recent A start.

## Before scoring

Exploratory. The four S19A paired dates and S06 depth histories were
already used, including the direction of the #465 effect. Reuse
[T-244](../theories/failed/vowel-move.md) offsets and pairs 119a/b,
078a/c, 090a/b and 091a/b. Hold each date out for prediction. Show
April 1 separately as spent. Other whales and travel times unknown.

- Clock starts at a labelled B end. Issue every 250 ms from +.25 to
  +5 s while B has not restarted. Forecast the next wearer start in
  (now, now +.25] on B. As in #466, conditional on a next marked B
  start in the same REC within 60 s. Future disputed rows are targets
  too. Count excluded, unseen and terminal waits. No silence inference.
- Use only clicks through now. A warning means the latest observed
  click on A's tag in a wearer row with ≥2 marks so far is ≥.25
  and <2 s old. Do not require B's tag to mark the same sound. Also
  test the warning from B's nonwearer rows. No filtering by future A
  marks. Use integer clocks. Keep double credits initially, separately
  remove disputed intervals and exposures under the #458 screen.
  Read movement histories on both tags through now. Require issue
  within each tag's annotated span. Assignment and clocks retrospective.
- Logistic hazard, one row per tick. Baseline includes B elapsed tick,
  prior B interval and call length, recent counts of B and earlier A
  activity, both depths and vertical motion. Lock exact features and
  regularization before any scores. Multiply baseline odds by .781 after
  A pauses (from #465/#466), without refitting. Also compare with B's
  history alone. A shared rhythm, slow state or miscalibration could
  explain a gain. Challenge by shifting A marks locally, moving clocks
  by ±100 ms, and comparing to a constant odds cut on all ticks.
- Sum log loss per eligible wait, average within each date then equally
  across dates. Require ≥10 warned waits and ≥10 starts per day on ≥3
  dates including April. Need ≥.001 nats per wait saved against both
  baselines, positive against full on ≥3 dates including April and
  after dropping each date, better than constant and all ±3, ±5, ±7 s
  shifts. Nonpositive mean saving against full retires the rule for
  these forecasts. Weak support or failed controls leave a cross-whale
  interpretation inconclusive. Show exact date sign flips.
- Rebuild histories independently and verify the held-out fits and
  totals. Include all prediction keys, errors and misses in the replay.
  No rescue by tuning on dates scored here.
