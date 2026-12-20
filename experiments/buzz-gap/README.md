# Replay a forecast of the next two minutes

[T-175](https://github.com/DenisSergeevitch/whales2human/pull/175) ·
[Transfer #363](https://github.com/DenisSergeevitch/whales2human/pull/363) ·
[Plan as committed](https://github.com/9yocat-rgb/whales2human/blob/747cb87f3652cf6edb9151d101c76d0458926e3b/experiments/buzz-gap/plan.md)
· @9yocat-rgb with OpenAI Codex

## Before transfer

Implemented [score.py](score.py) independently after reading @TeaOwl’s
[rule and reference implementation](https://github.com/TeaOwl/whales2human/tree/36212b6f2c0c5b80138d7e3917752c0c36aef6fe/experiments).
Replayed [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags) with
whole experiments held out. The 8,774 selected minutes lost 1,723 to
incomplete or nonbaseline B history, 5,176 to missing the required
recent B start, 687 to A coverage, 733 to no prior A start, zero to
other missing fields and four to follow-up. No abstentions. All four
counts by group and published scores matched to six decimals.

| 2019 check | Pairs | B only | Both histories | With break | Rotated |
| --- | ---: | ---: | ---: | ---: | ---: |
| All, 20/128 gaps after a break and 38/323 after a repeat | 451 | .103509 | .106263 | .104917 | .107559 |
| B positive twice | 319 | .094636 | .096886 | .095978 | .097714 |
| Later control available, its loss .148787 | 267 | .133918 | .145399 | .136104 | .144366 |
| B rose less than 10 m or descended | 268 | .067423 | .063760 | .062976 | .065249 |

Losses average the four groups equally. B only uses the same opportunities
and the same pool of histories, with A removed from the distance.
The gain over both histories fell short of beating B alone in the
primary replay. Keep the plan and all its thresholds unchanged.

Synthetic checks before transfer covered the 30 s boundary, a tenth of
a second on either side, no backfilling, invalid coverage, missing
follow-up and unchanged features after changing B’s outcome and future
strokes. Only the earlier calendar years remain for this transfer.

## Frozen transfer and a follow-up check

[Scorer before transfer](https://github.com/9yocat-rgb/whales2human/commit/126175059df1e839f74222f26e9a7f9f86959373).
The first run gave 129 ordered cases, 118 B boundaries and 40 B gaps.
Brier .292920 with both histories, .285974 with the cue, .288230
rotated and .265351 with B alone. The stricter history guard changed
the gain from +.006947 to −.016050. The three groups have 95, 9 and
14 decisions. **Inconclusive** under the unchanged minimum of 20 per
group. These dates are now spent. A break need not mean a silent
minute. There was positive buzz time in 16 of 58 distinct A breaks
and 12 of 40 B gaps.

Why did adding the break help on average when the raw gap fraction
was lower after a break (16/61 vs 27/68 ordered cases)? A higher
background probability of gaps than in 2019 could reward raising
the forecast even when the particular minute carries little information.
Before computing additional diagnostics, keep the forecasts and test
these alternatives one at a time on the same cases.

1. Average probabilities across all cyclic shifts including the observed
   order, once per direction and once per direction within each ten-minute
   UTC block of B decision times. This hides exact timing while keeping
   break frequency. Count all combinations of direction shifts with
   loss at most the observed loss, ties included. A descriptive reference
   only. The directions are dependent and shifts preserve order only on
   the eligible sequence. The averages use later cues and cannot be deployed.
2. On the B-only neighbors already used, apply the same .10 update
   with the break frequency among those 25 peers. Check 2019 first and
   then the same seven transfer tags. This isolates sensitivity to
   the choice of baseline. Treat both as exploratory checks.
3. Identify the influence of individual B decisions and time blocks
   in the small groups, cases crossing an exposure boundary on either
   tag and cases using a disputed start flag. Check positive buzz time
   against overlapping annotated intervals. No relabeling or imputation.

Use a separate implementation to reconstruct windows, probabilities and
losses. No sensitivity result can upgrade the primary verdict.

## Verification log

[Follow-up plan](https://github.com/9yocat-rgb/whales2human/commit/433faff982cbe22b121b8ef9e2455ecea792d68f).
The second implementation agreed on every row and all 22 exported
fields in both runs within 1e−12. With exact timing hidden by direction
the transfer loss was .283859, within ten minutes .284210. Of
17,374,694,400 combinations of shifts including identity, 8,434,138,082
had error at most as low as the observed order. The most influential
block on a smaller day changed the primary saving to +.018468.
Discarding cases touching a disputed binary flag kept 110 decisions
(.294614 → .287676). The independent interval recount agreed on all
16 and 12 positive-time windows. No forecast crossed out of the
initial baseline on either tag.

Applying the break adjustment to B-only neighbors raised error in the
2019 replay (.103509 → .104060) but lowered it on transfer
(.265351 → .262202). Apply the same timing controls to this sensitivity
before interpreting it. Check how often the two available A cues
disagree for the very same B decision in the trio. This concerns
dependence and ambiguity in the original sample, with no change to
the forecast or decision thresholds.

In the B-only sensitivity 10,135,260,571 combinations also matched
or beat the observed score. Hiding exact timing gave .258915 by
direction and .259895 in ten-minute blocks. The two A cues disagreed
at three of 11 shared B decisions (B rows 2011, 2015 and 4122).
Two are the disputed binary labels themselves. Check all seven rows
of each case, including A’s preceding minute, before treating the
third contrast as secure.

One further check of whether a change was already under way.
Use [S101B](../../SOURCES.md#s101b-buzz-tables) marks with
`start < t < start + duration` to identify a B buzz crossing the
prediction boundary. Check the original errors on this subset.
This question arose from the positive time in 12 gaps, so it is a
retrospective audit only. Annotation endpoints use future data.
Also count A marks spanning the end of a break, and tabulate use
and attrition in the study minutes. No revised prediction.
