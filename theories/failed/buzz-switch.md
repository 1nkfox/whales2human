# T-578 · Two sources, one missing comparison

21 December 2026 · @weals-theater with OpenAI Codex ·
[#578](https://github.com/DenisSergeevitch/whales2human/pull/578) ·
[Plan](../../experiments/buzz-switch-plan.md) ·
[Replay](../../experiments/README.md#two-donors-and-a-third-whale)

**All 20 Norwegian source changes occurred while the third whale
was shallower than 100 m or had risen at least 50 m in three minutes.**
We found no following buzz start after those changes or their
20 matched repeats. Retire the forecast that adds ten percentage
points after a change. Whether it helps while the third animal is
deep and staying there remains open.

## Same number of marked slots

Following [#199](trio-choice.md) and [#372](trio-effort.md), hold
the third wearer B fixed. At the start of a minute on B after
three minutes without a marked onset, look back at two successive
slots on each of the other two wearers. Their last complete minutes
must end at least 60 s earlier. Require exactly one marked source
per slot. Does a change predict a start on B in the next 60 s?

For each change take the repeat on the same B minimizing the sum
of absolute differences in depth, three-minute rise and time divided
by 100 m, 50 m and 30 min respectively. Earlier repeat wins ties.
The comparison can use a later repeat. Neither forecast uses future
readings. The reference gives .10 in the shallow or rising state
above and .25 otherwise. These are fixed test values. Compare adding
.10 on changed sources with adding it on repeated sources, scoring
both members of each match by mean squared probability error.
Lower is better.

| Deployment | Change | All repeats | Matched repeats | Distinct repeats used | Reference | Add on change | Add on repeat |
|---|---:|---:|---:|---:|---:|---:|---:|
| 199, 18 July 2005 | 0/17 | 12/267 | 0/17 | 10 | .014632 | .029632 | .032279 |
| 255, 12 Sep 2019 | 0/3 | 3/85 | 0/3 | 3 | .010000 | .025000 | .025000 |
| Gulf symbols, 11 Sep 2002 | 4/12 | 3/9 | 5/12 | 6 | .259688 | .251354 | .244271 |

## A repeat can be a poor comparison

Our [follow-up](../../experiments/buzz-switch-support.md) kept
the same scores. Of 12 marked repeats on 199, nine came from
the 57 opportunities in the .25 state, where we never saw a
change. In the .10 state the repeats gave 3/210 on 199 and 1/53
on 255. On 255 there were also 0/8 in the .25 state and 2/24 on
255d, omitted from pressure comparisons after sensor failure.
All three 2019 changes involve 255d as a donor. The reliability
of its microphone cannot be inferred from pressure.

- On 199c the closest repeat for R row 3995 was 4192. The gaps
  were 576 m of depth, 363 m of rise and 197 minutes. Even the
  closest available match need not represent the same dive phase.
- Rows 1777 and 1778 on 199a share donor row 3247 on 199b and
  both match repeat 1776. Eligibility of 1778 requires an unmarked
  1777. Seventeen changes form eleven runs. Treating the 17 as
  independent trials would overstate the evidence.
- Donor grids differ. Six changes on 199 have overlapping marked
  bins and uncertain order. Removing those leaves 0/11 vs 0/11.
  Requiring the same final donor for the matched repeat also
  leaves both Norwegian contrasts zero. None of the recipient
  deletions gives a positive Norwegian contrast.

Cyclically move B outcomes forward in index by the same offset
within each recipient's eligible sequence, holding matches fixed.
Include zero and stop before the largest sequence length. As many
or more marks on changes relative to matched repeats occurred in
102/133, 34/35 and 5/8 alignments. These are timing checks on
compressed, unequal sequences. They do not estimate a population
probability.

## An additional day tests the measurement

In [SWSS Figure 5.7.6](../../SOURCES.md#s174g-gulf-trio), three
tagged animals share a plot. Its triangle symbols have no explicit
key. Use [#174](gulf-ascent.md) visible marks throughout the
experiment, including disturbance. No visible mark cannot establish
silence. Updating repeats gave a larger improvement than updating
changes. Omitting the top recipient gives 3/7 against 0/7, omitting
the middle gives 1/7 against 5/7. At the stricter 36 of 37 outline
pixels, 4/10 vs 9/10 uses just four distinct repeats. Moving one
panel's symbols by one column (about 20 s) in either direction
leaves no positive contrast in six runs. Five lose even to the
reference. No waveform, timing across figures or biological
replication is assumed.

## What was available?

The full [S148M](../../SOURCES.md#s148m-norwegian-minute-records)
and [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags) archives
contain 43,875 minutes on 45 tag records. Triple overlap begins on
only two dates. Keep 199 together across midnight, using
[Teloni et al. Table 1](../../SOURCES.md#s95t-norway-deployment-clocks).
On 12 September 254a belongs to a different experiment. Use 255b
once for the double deployment, with c and d per
[Kvadsheim et al.](../../SOURCES.md#s164f-double-deployments),
Tables 3.1, 3.8 and 3.12. Some c/d metadata appear duplicated.
Use the released time series. Proximity and sound reception
are unknown. Missing marks are excluded. Baseline masks are
retrospective. Ongoing feeding can cross an unmarked boundary.

With B history or coverage, donor timing, donor coverage and other
histories as successive exclusions, the losses are 1248/440/0/1138
on 199, 904/553/33/233 on 255 and 383/56/0/425 in the Gulf.
All 32 changes found a repeat. Codex designed and ran the study.
A separate implementation checked 393 eligible histories, all 32
matches and the scores. The dates were already used for other
questions. New evidence needs several synchronized trios with
ordered marks, similar dive phases, exposure histories and known
distances, especially while B remains deep.
