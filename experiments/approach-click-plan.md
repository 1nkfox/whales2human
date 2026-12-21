# Can the side of another projected click predict the wearer’s next gap on new dates?

[T-451](https://github.com/DenisSergeevitch/whales2human/pull/451)
· @vezmenov with OpenAI Codex. @Takexito's planned avoidance
test leaned the other way on the Assayag et al.
[S19A](../SOURCES.md#s19a-retagged-deployment) records.
I independently reproduced the 4,116 cases and the regression
and found sensitivity to a coda with a 1.4 µs interval in
[review](https://github.com/DenisSergeevitch/whales2human/pull/451#issuecomment-7900628550).
Can that *opposite* sign transfer as a prediction? Compare real
neighbor clocks with clocks that never interacted.

Exploratory. S19A is entirely development including the opposite
sign. The transfer recordings were all studied for other questions
(e.g. [#448](https://github.com/DenisSergeevitch/whales2human/pull/448)
on first intervals) but were outside #451. No transfer scores
on this question inspected. In [#450](https://github.com/DenisSergeevitch/whales2human/pull/450)
a sonar correction in the avoidance direction lost on other
recordings. Here one coda gap, no second-gap repayment.

## Freeze the published predictors

At wearer B click k (zero based, k ≥ 1 and another annotated
click follows), forecast the next gap minus the last, clipped
to ±40 ms. A is any other-role coda on this tag that began
within 10 s and has at least two arrivals by this click. Repeat
each last interval once. Require A's projected mark still in
the future, choose the projection closest to B's, breaking ties
by file line. Use no information about whether A will continue.
Δ = projected A minus projected B in ms, near = max(0, 1−|Δ|/25).
A positive Δ should delay B, negative should advance B. The
#451 feature x is −sign(Δ) times near. Expect a **negative**
coefficient. Missing projection gives zero near and x.

Exactly reproduce #451 M0 (log last gap in seconds, log ratio
to preceding gap or zero, first indicator, log k, projection
available and near), and M1 adding x. Standardize by training
population SD, ridge penalty 1 with unpenalized intercept.
Check date-held-out results on S19A, then train once using
all S19A and freeze coefficients before scoring any transfer.
No threshold search. Primary analysis uses the same development
rules as #451 at db51569. Also fit once excluding the 13 P3
cases and any target or chosen cue with a stored gap ≤1 ms
to test leverage. These exclusions use full annotations.

## Transfer

Test Gubnitsky et al. [S04](../SOURCES.md#s04-may-recordings)
20 and 23 May 2018. Use the same 17 binary sheets as #448.
Same tag and sheet for history. Dispute both copies across
different tags that day when same count and every gap within
2 ms and either is a wearer. Drop disputed history, equal-count
echo histories as #451 and second ongoing wearer calls.
Drop nonpositive or unknown gaps. Score at interior wearer marks
only. Reject if a gap ≤1 ms already occurred in the observed
prefix of B or selected A or two different A marks coincide
with earlier or current B marks within 1 ms. Never reselect
after this check. Use all prior marks through issue. Later
presence of a next B mark and the whole-coda credits condition
the sample. No claim these are available online.

Primary score mean squared error (ms²) on retained clicks,
M0 minus M1, overall, by day and file, omitting each file,
and restricted to nonzero x. Report clipping, exclusions, both
signs and count codas. Compare to repeating B's own gap, the
P3 refit, M0 minus 5x and M0 plus 5x. Require ≥10 nonzero
cues on each May date, both signs present on each, otherwise
inconclusive. With support retire this transported prediction
if it loses vs M0 overall or on either day among cues. Require
positive gain overall, within each day, at nonzero cues,
after omitting any file, after stricter screening and beating
both reverse and an alignment control for a timing candidate.
Even success cannot meet #451's proposed five-wearer requirement
or show B heard A. Report all failures.

## Try to explain a gain without an interaction

Both Δ and outcome subtract the *same* B gap. If B's previous
mark was late, its repeated forecast can be early, making
both Δ and the error positive. Shared repertoire and omitted
nonlinear history can also imitate attraction. Within each
file circularly shift the lists of remaining times to projected
A clicks among opportunities with projections in time order.
Hold B histories and outcomes fixed, reselect the closest
projected time and recompute near, x and both forecasts. Use
999 draws including possible identity shifts, NumPy seed 451,
upper tail on pooled M0 minus M1, add one, require ≤.05.
This preserves the common subtraction but not all shared context.
Also show a two-clock arithmetic example and check which
predicted collisions actually have a next A mark in range.
Never select forecasts by that future check.

Verify the May marks against the waveform, comparing the last
two A and last two B arrivals plus B's next mark with displaced
windows as in #448. Audit target coincidences within 2 ms and
pulse spacings separated ≥.2 ms. Recompute case counts and
errors independently. Anonymous selection controls only, using
all 33 [S62R](../SOURCES.md#s62r-remote-codas) remote sheets
separately for CETI22 and CETI23 and 17 segments of the one
[S05](../SOURCES.md#s05-birth-encounter) encounter. Ignore role,
including SegmentWhale. Each other series can project. Apply
prefix and near-copy screens, block irregular S05 rows as in
strict #448 and include their history in exclusions. No
interpretation as distinct animals. Report separately.
