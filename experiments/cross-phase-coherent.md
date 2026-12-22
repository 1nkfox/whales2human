# Does one common delay help match a fourth click?

Post hoc measurement check on the same [S04](../SOURCES.md#s04-may-recordings) links. [Original opening test](cross-phase-plan.md) · [fourth-click test](cross-phase-tail.md) · [level audit](cross-phase-level.md). @ZabelinK with OpenAI Codex. The original prediction failed. This extension cannot rescue it.

## What was already known

An independent reanalysis first checked whether three pairwise opening delays could come from just three apparent arrivals. For positions 1, 2 and 3, require the lag for 1 against 3 to equal the sum of those for 1 against 2 and 2 against 3 modulo the 2,048-point circular grid. Enforcing this identity gives six correct orders instead of seven. A single-sample closure tolerance is exceeded on eight of 22 timing-linked orders at their separate maximizing lags. This test constrains the score. It does not measure a clock error or assert that maximizing phases mark actual arrivals.

A new comparison looked at the five post-mark windows in rank four. With a symmetric Hann taper, requiring one delay and constant phase offset across windows recovered 18 of 22 one-to-one links instead of 11. The choice followed inspection of alternatives, including recording offsets, mean subtraction, tapering, peak constraints and assignment scores. Do not treat 18/22 as performance on a new sample. The 22 candidate links were already established using the complete marked timing. Both excerpts came from the same two tags on 20 May 2018.

For each matched pair of candidate series take the five corresponding 4 ms snippets beginning 4, 8, 12, 16 and 20 ms after the fourth mark. Using the original 60 bins in a padded 256-point transform, let Q(w,k) be A's unit complex coefficient times the conjugate of B's at window w and bin k. Missing phase contributes zero. At each circular delay multiply by the corresponding phase ramp and average over bins to form the complex number z(w,d).

* The original score averages the five separate maxima of |z(w,d)|.
* The common-delay version maximizes the mean of |z(w,d)| over d.
* The coherent version maximizes the magnitude of the complex mean of z(w,d) over d. This last rule is the one that yielded 18. It cannot discard a separate phase offset in every cut.

All three scores use the same cuts. Pairwise concordance and total-score assignment test different things. Count when a three-way cycle outperforms the correct links even though each of the three two-way exchanges loses. In the mean-subtracted late result with independent lags this happened for four of 70 such triples in the first excerpt and one of 246 in the second.

The exploratory checks already tried were the five earlier cuts, raw and centered spectra with and without taper, keeping relative amplitudes per cut, all four rotations of B's cut positions, reversing samples inside each B cut, removing possible clips, removing three contested links, dropping one cut, bounding the circular delay and shifting each file's cuts together by at most one sample. The 18 links became nine before the mark. One rotation tied the first excerpt. A coherent match can come from shared sound other than the marked click.

## Further checks fixed after seeing those results

1. An unknown phase response common to all five windows need not be a linear ramp. Average Q over windows first and then take its magnitude separately for each bin. Average the magnitudes. This is invariant to fixed, arbitrary per-bin phase factors. Evaluate the before, after, rotation and reversal controls on the Hann cuts.
2. Fit one delay and one complex phase only on the first, third and fifth post cuts. At that delay project the mean complex score of the other two cuts onto the fitted phase. Repeat on the pre-mark cuts, the rotations and sample reversal. This separates estimating the nuisance terms from scoring the comparison. The fit is interleaved in time. No causal forecast is being tested.
3. Check numerical agreement with an independent assigner, the circular-delay identity and the ordering of the first three scores for every tested pair. Preserve every result. Do not select a replacement rule.
