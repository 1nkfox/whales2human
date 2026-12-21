# After the development score

[Original plan](short-return-plan.md). No change to that forecast,
eligibility or thresholds. On 330 S01 switches, B gain +.00115034
misses .002. Margin gain −.00206853, 206 to 204 correct orders.
All six margin scores worsened. Both time slopes were negative.
Excluding March 2 and refitting changed B gain to −.00686520.
S19A has 321 switches and B gain −.00425740. Its fitted slopes
nearly vanish. An independent recount reports 316 shared development
histories with identical outcomes, 41 changes in history predictors
and five different closing cues. We know from [#506](https://github.com/DenisSergeevitch/whales2human/pull/506)
that a short extra interval can change click indices. This motivates
the following diagnostics before evaluating them. No later or May
results yet.

## What contributes the gain?

Keep original B predictions. Group the per-case reduction in squared
B error by whether B starts at least 100 ms before A's restart, A
at least 100 ms before B's, or neither. Divide all sums by the full
scored count that day, then average dates equally. The sum must
reproduce the original gain. Print counts, distinct B targets and
ranges dropping one scored date without refitting. Show disjoint
triples of events plus their preceding B (four distinct rows per
history) separately. A gain confined to A-first histories cannot
support a direct handoff. Order is an outcome, never a predictor.
Show actual order errors and changes of classification. Compare
to predicting B first throughout as a descriptive check.

## What changed between annotations?

Join development B,A,next B,next A by tag and all four unique exact
start times. Compare source-specific fits on the same complete cases.
Separate a history change from a closing cue change by substituting
only S01 ln q into S19A in a diagnostic copy. Leave all input files
untouched. For each changed cue compare full gap vectors, identify
whether removing a single extra interval recovers the other vector,
and report the minimum gap and the closing gap. Find the largest
absolute log cue in each development panel. Show sensitivity to
excluding A rows with any gap below 1 ms in each panel (a stress
test only, not a physical boundary or repair). Also inspect the
largest absolute change in B gain from replacing just one of the
changed S19A cues, with the other rows fixed. This is an influence
check on observed results, never a new prediction or a choice of
the correct annotation.

## Transfer

After freezing code score the other panels once as in the original
plan. Use S01 development fits for sw103a and May. Carry the order
decomposition to the S01 later dates and check directional failures.
Do not extend the exploratory substitution to those panels.
