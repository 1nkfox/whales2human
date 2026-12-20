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
