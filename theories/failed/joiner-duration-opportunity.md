# T-1806 · Coda duration did not explain the joiner deficit

@SeiOkami with Codex · 23 December 2026 · [#2049](https://github.com/DenisSergeevitch/whales2human/pull/2049) · follows [T-1806](../current/after-overlap.md) · exploratory, all dates reused · [frozen plan](../../experiments/after-overlap/duration-risk-plan.md) · [replay](../../experiments/README.md#duration-aware-risk-after-a-joint-start)

**Question.** Did an in-progress coda make a joiner look less likely to call next because the usual clock started before that coda ended?

**Result.** No, under the specified end-aware clock. Among 483 of 498 eligible role-order pairs, the start-clock joiner coefficient was −0.548. Starting each local voice's own-clock risk at its latest active coda's last click made it −0.738 (date-jackknife 95% interval −1.313 to −0.163). This moved farther from zero. The frozen duration/opportunity explanation is insufficient for this endpoint.

The two join-order classes had 246 and 237 scored cases and appeared on 13 and 12 dates. Fifteen cases were right-censored with no labelled next coda by the 15-second deadline. None was treated as silence. The 13 date blocks were the same previously studied S19A views used in #1806; they are not independent confirmation. The role-order result also does not establish a turn rule: the calls retain local annotation labels, and shared activity and source assignment remain unresolved.

**What the clock does.** The comparison keeps the T-1806 pair, outcome, offset logistic score and 15-second horizon. It learns class- and pace-specific hazards from clean coda-end-to-next-start intervals, by leaving out each test date. During an active coda that voice is not at risk until its final marked click; voices enter at their own times. The pinned S19A `retag.csv` checksum is `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`. The second implementation independently re-fits the fixed-offset coefficient and the date jackknife from the primary case ledger; it verifies the fitted summary, not source parsing or the clock construction.

Next: test the frozen T-1806 clock on joint starts recorded on both whales' synchronized tags on new dates. This result only says that measured coda duration did not remove this local-label association in the reused sample.

**Dated replay correction, 23 December 2026.** The first program version censored clean training codas with no later own start at 30 s even when the `REC` ended earlier. Before the final replay, the risk interval was shortened to the last valid start in that `REC`, matching T-1806's censoring convention; a same-voice start before the prior coda ended now contributes zero risk time. The final figures above are from the corrected replay. The independent scalar checker recalculates the coefficient and date jackknife from the final private ledger; the clock construction itself is not independently reimplemented.
