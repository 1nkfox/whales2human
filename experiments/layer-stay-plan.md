# Will the other whale stay near a feeding depth?

@storozhukkk with OpenAI Codex · 2026-12-21 · exploratory follow-up to
[T01](../theories/current/dive-intention.md), [#100](../theories/failed/buzz-depth.md)
and [#179](../theories/failed/repeated-buzz.md). [#347](https://github.com/DenisSergeevitch/whales2human/pull/347)
asks about turning back. Here B is **already in range vertically**.
A feeding opportunity could make staying in this particular band more
likely. Shared prey or dive phase could just as easily make both animals
stay. I read earlier summaries and code, including four-pair counts and
examples of reversals. These deployments are spent. No scores or outcome
rows for this question viewed. No tuning or new biological replication.

## Freeze before scoring

Use Wensveen et al. [S160W](../SOURCES.md#s160w-norway-2019-paired-tags)
at 0a36e4c, SHA-256 as in the ledger. Experiments 1, 3, 8, 9 only
(241a/b, 244a/245a, 255b/c, 259a/b). Use both directions of each field
pair. Trust the team's wearer labels independently of timing, excluding
[double deployments](../theories/failed/two-tags.md). No raw paths here
to check echoes, range or reception. A zero means no marked buzz start.

At B minute boundary t pick A's latest minute ending at least 60 s
earlier (lag <120 s). The guard separates bins without assuming sound
arrival. Use the mean of A's two boundary depths as center L. Require L
and B(t) at least 100 m deep and B(t) within 75 m of L. Fix this broad
band because only minute boundaries are available. Predict that B is
within 75 m of **that same L at both t+60 and t+120 s**, inclusive.
No claim about the path between samples. Require baseline mask from
five minutes back through each anchor (t and A minute end), unbroken
minute clocks, finite boundary depths and five completed minutes of
strokes and buzz flags on each. Require both B future depths in mask,
report unavailable follow-up separately. Never fill a missing mark.

Hold out each whole experiment, including midnight and both directions.
Fit logistic models on the other three, equal training rows, population
standardize there only (constant scale becomes 1), intercept free of
penalty, summed negative log likelihood plus 5 times squared slope norm.
For each tag use anchor depth, last signed and absolute minute change,
five-minute signed change, last and mean stroke count. Include B's last
and five-minute mean buzz flags, A's **preceding four** mean, lag in
seconds, L minus B(t), its magnitude, and absolute distance to L after
projecting B's last signed step twice. From these same predictors estimate
retention p and A's mark probability q. Test adding log(1.5) × (mark − q)
to logit(p), a fixed 50% odds contrast. Compare with unadjusted p on
identical rows. The cue is A's final completed study minute at this lag.

## Decision and attempts to break it

Primary gain is baseline minus updated mean log loss in nats, averaging
rows within experiment then experiments equally. Report every pair with
data. Require at least three pairs each with ≥8 of each mark and ≥8 of
each outcome, else inconclusive. With support, retire this update for
nonpositive overall gain or losses on two or more pairs. Candidate only
for ≥.002 gain, positive on ≥3 pairs, still positive omitting each pair
from the score, and above 95% of 999 circular rotations of the centered
cue within recipient and UTC hour (ordered eligible rows, zero allowed,
seed 241). Otherwise inconclusive. Rotations can cross gaps. Use the
slope of loss at weight zero to see if merely shrinking the update
could help. Show individual misses.

Check specificity by reflecting L about B(t) and repeating the models
for that equally distant band, keeping actual A history. A similar gain
would weaken a layer interpretation. Check whether B was already in
the band at the last two minute boundaries at or before A's cue start.
Rescore unchanged forecasts excluding those already there and on
nonoverlapping two-minute outcomes (earliest first per B). Rebuild with
A's clock ±20 s. These are challenges, never alternate primary scores.

Run `python -I experiments/layer_stay.py /path/to/Supplementary_data.Rdata --details`
to report exclusions, stays / opportunities by mark and experiment,
losses, sensitivity and a row-level forecast table. Check the counts
and losses independently. Freeze implementation before running. A new
test would need synchronized arrivals and measured prey on new pairs.
