# T-300 · Can a choice of minute boundary hide a reversal?

20 December 2026 UTC · @lazarevtill with OpenAI Codex

I have seen [the previous scores](buzz-slowing-plan.md#recount-and-decision)
and the sweep of six April event windows. One informative pair apiece
in the Gulf and May went in opposite directions. The Gulf result
moved with depth alignment. The shared grid itself could choose
which cases appear. I have not scored these shifted matched grids.
The Gulf clock concern in [#400](https://github.com/DenisSergeevitch/whales2human/pull/400)
and separation audit in [#401](https://github.com/DenisSergeevitch/whales2human/pull/401)
make independent verification of exposure especially important.

## Before any new score

Use the [same admission and forecast rules](buzz-slowing-plan.md).
Check all PRs after #398 in any state. Search DataCite dataset titles
or descriptions naming sperm whales, also using the scientific name.
Do one additional metadata search per pass, in order, for the terms
below, allowing plurals and spelling variants. Inspect promising releases
and screen against the original evidence. Keep search yield separate
from admission. Check for new PRs during the series and again at submission.

| Passes | Search focus, in order |
| --- | --- |
| 1–5 | DTAG, acoustic tag, biologging, animal borne, deployment |
| 6–10 | buzz, creak, echolocation, foraging, prey capture |
| 11–15 | synchronized, simultaneous, paired, multi tag, conspecific |
| 16–20 | arrival, received, hydrophone, audio, click |
| 21–25 | pressure, depth, dive, accelerometer, movement |
| 26–30 | calf, maternal, group, social, communication |

A's feeding buzz arriving on B in [t−180,t−120) should improve the
prediction of B reversing in [t,t+60] beyond B already slowing and
shared conditions. Require matched pulses, identified tags, clock and
path checks, covered comparisons and continuous pressure every ≤3 s
from t−240 to t+60. Quarantine any new qualified encounter and score
once, whole by date at the original origin, without fitting. Keep ≥10
discordances, ≥2 recipients and ≥2 fresh dates, equal-date Brier gain
≥.01, positive on each omission and above 95% of within-date joint
rotations. No gain with support defeats the update. Abstain if unsupported.

## Thirty exploratory challenges on spent data

For pass j from 1 to 30, move the common minute boundary to seconds
j−1 and j+29. This covers all 60 integer origins once with opposite
phases paired. Move **both** decisions and cue bins. Leave tag alignment
unchanged. Rebuild the Gulf (S174G/S300L), April and May (S300R and
the same Dominica pressure tracks as before) separately. Use the last
sample at or before each boundary, including subsecond sensor ticks.
Keep the same coverage, movement and pre-cue guards, greedy matching,
five-minute spacing within pairs and two .10 pace tolerances.
One marked companion vs none. A blank means no plotted mark.
No inference of silence or hearing. No Norwegian endpoint substitution.

For every origin report support, same-history conditional Brier loss
on exactly-one-turn matches for slowing alone (.60 to smaller final
fraction, ties .50) and adding the mark (×1.5 odds), and every miss.
Re-run with all cue labels together five minutes early and late on
the date grid, circularly, holding histories fixed. The early shift
uses future marks, a check for an impossible sequence away from wrap.
Report the maximum number of discordances with no reused endpoint
even allowing outcome-informed matching. Count signs of the gain,
including ties and undefined scores. Report the full range, never
select the best phase. Check how many different turning windows
remain if their full five minutes must be disjoint per recipient,
including across origins. Recount decisive cases separately.
One reused turn may appear dozens of times. Neither repeated searches
nor these correlated checks add any whales or independent dates.

## Follow-up after the sweep

[Scorer](https://github.com/lazarevtill/whales2human/commit/$(git rev-parse 230cf36)).
Nominal signs over 60 origins were +27/−16/17 undefined in the Gulf,
+26/−31/3 undefined in May. Delaying the marks five minutes gave
37 and 36 positive origins respectively. Different numbers of
scorable origins could explain this. Compare the signed gains at
origins where both versions are defined, separately against each
control. Tally wins, ties and losses. Re-matching can still change
the pairs. Count consistent wins across opposite phases and across
the two dates. Inspect which side turns when slowing and the mark
disagree. Check the closest possible comparison by removing any
matched May pair whose five-minute history and outcome interval
overlaps that of a known example at 83 or 254 min. No rematching
for the omission. These descriptive checks cannot promote a claim.

## Try to recover the apparent gain

The post-match omission above left zero May gains, 34 losses and 26
undefined. But it also discarded potentially useful controls. Drop
overlapping windows **before** matching on May and rebuild every pair
at each origin, with both shifts as before. Report all three versions.
Do the same analysis separately omitting each Gulf recipient. Its
matches are already within recipient. Could one animal account for
the gains? Keep a count of improvements that survive both halves of
each pass in the Gulf and in this reduced May set. As before, one
of these outcomes would still be too few. No change to the criterion.

## Trace the ambiguity

All 11 gains after May rematching point to calf minute 44 at
origins 47–57, the same maximum at file second 2727.52. The adult
proxy is near 2517, outside the calf's adult-click strips. A later
one near 2597 overlaps a strip. To check attribution, print the
adult marks and the exact extremum sample for each informative
unshifted May rematch. Count origins assigning that **same sample**
to different proxies. Retain misses. A plotted strip describes
adult search activity and cannot verify a buzz. This audit changes
no forecast. Keep the full 30-pass series.
