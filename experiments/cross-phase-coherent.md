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

## Results of the two additional checks

The comparison allowing one consistent phase per frequency gave **22/22** assigned links and 114/114 pairwise wins on the late Hann cuts. This is a striking diagnostic in a hand-selected task. It uses no delay search. It compares temporal changes of phase, bin by bin. The alternative odd-to-even prediction of a single common delay and phase gave 14/22 assigned links. Neither result is evidence of a stable channel or a new encounter.

| On the nine and thirteen supplied series | Arbitrary fixed phase per bin | Fit one delay and phase on three cuts, test on two |
| --- | ---: | ---: |
| Before the fourth mark | 4, 3 | 2, 4 |
| After the fourth mark | 9, 13 | 7, 7 |
| Rotate B windows by 1 | 9, 7 | 3, 4 |
| Rotate by 2 | 5, 1 | 4, 5 |
| Rotate by 3 | 6, 3 | 2, 3 |
| Rotate by 4 | 9, 4 | 4, 3 |
| Reverse B samples per cut | 0, 2 | 2, 0 |

## Additional falsification after 22/22

For the fixed per-bin rule alone, keep all settings at five cuts, Hann and the original bins. Independently recompute the agreement by comparing every pair of within-tag phase increments and solve the assignment again. Check minimum assignment and swap margins and nearest neighbors in both directions. Reorder inputs to detect ordering dependence. Compare all 120 permutations of B's five windows, including identifying ties with the ordered result. These are descriptive controls on autocorrelated windows. They are not randomized trials. Repeat the score after per-cut centering, with no taper, and with one-sample offsets by file. For a test with no fit on the scored cuts, estimate the arbitrary bin phases from the three odd windows and project the two even ones onto them. Include before, rotations and reversal.

The supplied roster already presumes one matching partner per call. Challenge that restriction separately using all rank-four marks in the same four excerpts with the same ±24 ms of audio and no other mark within 26 ms. Require no agreement in annotated role, rhythm or order. Score the top partner for each of the 22 reference links among those candidates in each direction and report mutual first choices, ties and coverage. The reference links are the known positives. There are no reliable negatives among the extra candidates, so this cannot establish specificity. Do not select another slot or preparation on failure.

### Additional controls fixed before trying the larger rosters

The 22 post assignments are known. Before scoring the extra candidates, also allow every eligible annotated click of **any rank** in the opposite excerpt, with the same coverage and exclusion rules. Separately pool both opposite-tag excerpts. Where clipping matters, drop every candidate touching either full-scale rail in ±24 ms. Show both query directions. Count a strict success only when the reference score exceeds every alternative by more than 10⁻¹². A mutual result needs both directions. Compare the first- and second-ranked gaps and show a temporal magnitude rival that uses only the five Hann-windowed DFT magnitudes, normalized to unit length across all five cuts and frequencies. Keep every failure.

For a background challenge move the fourth mark in each linked series by an identical signed offset on both tags. Use ±.25, ±.50, ±1.25 and ±2 seconds. Require full ±24 ms coverage and no annotated mark at all within 26 ms on either tag, then repeat with 100 ms clearance. Compare against the original post scores on precisely the same subset of reference links within the excerpt. Show all counts including empty subsets, global assignments and swaps. Fewer than six surviving candidates is limited support, following the original late comparison. No pooled significance estimate. A quiet selection may favor different conditions than a call. Unmarked windows can still contain sounds or rolling reverberation. Matching an offset on both tags also reuses their original relative alignment.

### Separate candidate-set and assignment effects

The independent within-tag phase-increment check recovered both complete permutations. It found 14 mutual first choices within the supplied groups, 13 among all eligible fourth marks and two among all eligible clicks. Before computing a larger assignment, preserve the original one-to-one requirement by optimizing a rectangular matrix with every reference query and all eligible opposing candidates. Do this separately in each direction and report how many reference links remain. Compare with the corresponding mutual first choices, preserving these denominators. Do not select calls by the preferred direction.

### Timing and confusion checks added after seeing the larger assignments

The rectangular assignment recovered 20 of 22 in each direction among fourth marks and only one in each direction when every rank was offered. The original closed groups can be matched perfectly by sorting on time. Before further scoring, compare a time-only match on the fourth-mark alternatives in each excerpt. Sort queries and candidates separately by fourth mark. Match all queries in order to distinct candidates, skipping candidates if needed, minimizing the sum of absolute timestamp differences after estimating one unknown additive offset. Try all candidate-minus-query differences as offsets. One of them is a median for any fixed assignment. Use integer samples and report the full range of correct counts over tied optima. Fit from scratch in each direction, without clock calibration from the known pairs. This only tests the information in chronology with an assumed common time scale.

Classify the any-rank errors in each excerpt by whether the wrong click was in the right annotated series. Repeat after scoring a series by its maximum over eligible clicks and assigning distinct series. Longer series have more chances. Test for exact copies of the ten 4 ms snippets per endpoint elsewhere in any of the four audio streams, and overlap on the same recorded tape. Compare the intersection of perfect window permutations across excerpts. Also perturb the paired cuts independently by up to one sample per mark, all 81 combinations on each two-link exchange. Check the worst two-link margins separately from the whole assignment.
