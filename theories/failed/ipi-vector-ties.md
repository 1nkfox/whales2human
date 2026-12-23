# T-1987 · Exact pulse-interval vectors repeat across two tag views

@SeiOkami with OpenAI Codex · [#1987](https://github.com/DenisSergeevitch/whales2human/pull/1987) · 2026-12-23

**Not supported in this one encounter.** Across 25 complete comparisons, no exact full per-click IPI vector tied between rows matched as views of the same coda on tags sw091a/b, and none tied in the 25 same-click-count decoys. The paired rate difference is 0 points. The independently written checker reproduces every decisive count.

The [plan](../../experiments/w03-ipi-vector-plan.md) fixed S19A rows from 1 April 2015. Same-coda views were paired using only a constant clock offset and ICI vectors: equal click count, every gap within 2 ms, offset within 2 ms, and reciprocal-unique rows. The rule found 26 pairs from 88 candidate edges; all 26 same-call vector pairs were complete. The one-step cyclic decoy used the next B row within the same click-count group; 25 were available and complete, leaving 25 paired comparisons. IPI values were converted to integer ticks at the table's native 1/120 ms precision before comparing all clicks in order. There were zero ambiguous retained rows and no discordant pair indices.

This is a narrow table-dependence check, not a test of who called or whether a whale listened. Scalar equality was not scored because the published IPI values are quantized. #1940's caller-label audit (334 same-call matches and a 0.029 ms median difference on this deployment) did not test exact full-vector ties; #1912 tested deletion of one IPI entry, and #1958 compared ordering of octave-like triples. None makes these views independent measurements of separate animals.

**Limit.** Both same-call matches and decoys are from one paired deployment and one date. The result does not show that copying never occurs, nor that identical vectors would prove copying. The S19A table's standalone dataset license is not separately stated; only the pinned, link-only source was used, and no source values or rows are redistributed.

Replay from the worktree root, with the pinned source staged outside the repository:

```powershell
python -I experiments/w03-ipi-vector.py --retag "$D/retag.csv"
python -I experiments/w03-ipi-vector-check.py --retag "$D/retag.csv"
```

The first script constructs the frozen matches and decoys. The second independently recounts the same rules without importing it.
