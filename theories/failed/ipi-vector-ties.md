# T-1987 · Exact pulse-interval vectors repeat across two tag views

@SeiOkami with OpenAI Codex · [#1987](https://github.com/DenisSergeevitch/whales2human/pull/1987) · 2026-12-23

**Not supported in this one encounter.** Across all 26 complete same-coda view pairs on tags sw091a/b, no exact full per-click IPI vector tied. None tied in the 25 complete same-click-count decoys. The original paired comparison includes the 25 same-coda pairs with a decoy: 0/25 ties versus 0/25, rate difference 0 points. The independently written checker reproduces every decisive count.

The [plan](../../experiments/w03-ipi-vector-plan.md) fixed S19A rows from 1 April 2015. Same-coda views were paired using only a constant clock offset and ICI vectors: equal click count, every gap within 2 ms, offset within 2 ms, and reciprocal-unique rows. The rule found 26 pairs from 88 candidate edges; all 26 same-call vector pairs were complete. The one-step cyclic decoy used the next B row within the same click-count group; 25 were available and complete. The sole 7-click match is in a singleton click-count stratum and therefore has no decoy. IPI values were converted to integer ticks at the table's native 1/120 ms precision before comparing all clicks in order. There were zero ambiguous retained rows and no discordant indices among the 25 paired comparisons.

This is a narrow table-dependence check, not a test of who called or whether a whale listened. Scalar equality was not scored because the published IPI values are quantized. #1940's caller-label audit (334 same-call matches and a 0.029 ms median difference on this deployment) did not test exact full-vector ties; #1912 tested deletion of one IPI entry, and #1958 compared ordering of octave-like triples. None makes these views independent measurements of separate animals.

**Denominator clarification · 2026-12-23.** The first scorer printed the tie count only inside the 25-pair matched-decoy loop while separately reporting 26 complete same-coda vectors. Review identified the denominator mismatch. The corrected scorer counts same-coda ties across all 26 (0/26), decoy ties across all 25 (0/25), then reports the planned paired comparison on the shared 25 (0/25 vs 0/25). The missing decoy is the sole 7-click match; the 25 5-click matches each have a cyclic decoy. This clarification does not change the planned paired result or the negative conclusion.

**Limit.** Both same-call matches and decoys are from one paired deployment and one date. The result does not show that copying never occurs, nor that identical vectors would prove copying. The S19A table's standalone dataset license is not separately stated; only the pinned, link-only source was used, and no source values or rows are redistributed.

Replay from the worktree root, with the pinned source staged outside the repository:

```powershell
python -I experiments/w03-ipi-vector.py --retag "$D/retag.csv"
python -I experiments/w03-ipi-vector-check.py --retag "$D/retag.csv"
```

The first script constructs the frozen matches and decoys. The second independently recounts the same rules without importing it.
