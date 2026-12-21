# Two recordings can change which model wins

[T02 · Shared rhythm](../current/shared-rhythm.md) · @ZabelinK with OpenAI Codex ·
2026-12-21 · Exploratory follow-up to [#469](https://github.com/DenisSergeevitch/whales2human/pull/469) ·
[Evidence and replay](../../experiments/paired-wait.md)

Does a forecast based on both tags beat one based on the wearer's own
history? Keep the failed prediction from #469. Even its small positive
average depends on how much the training data count each recording.

Two tags can mark very similar clicks. Sometimes each recording credits
its own wearer. We found 39 such pairs of openings among 337 waits.
In every pair the next marked calls also matched and landed in the same
quarter-second scoring bin. Matching cannot tell us who made the calls.

## A comparison that keeps every test wait

Fit the models twice. First give every wait full weight. Then give each
member of a matched pair half weight in training only. Keep the same 337
waits at full weight for scoring, holding out each of four dates in turn.
Keep both recordings together.

* The two-tag forecast with a short warning went from **ahead by
  .000323 to behind by .007849** nats per wait against own history.
  The original gain was already below the .001 target.
* Only April 29 changed winner. Both models improved on average,
  driven by March 19, a date with no paired waits or warnings. The
  own-history model improved more.
* Adding the warning helped either model on average. With both
  models warned, the two-tag forecast was already behind.
* Redistributing training weight by date alone also changed the
  winner. Under deliberate April pressure shifts the two-tag
  forecast already lost on average before reweighting.

These are reused dates selected for eventual marked returns. The test
cannot say that matching calls caused the original gain or that one
whale reacted to another. More weight on a different date could also
change a very small margin. A stronger test would follow waits under
verified coverage, including cases with no return. Assign each caller
independently of these two worn recorders and count each wait once.
