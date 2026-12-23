## T-1709 year-only date sensitivity

The frozen plan's phrase “mean correlation over 42 ordered unequal-length pairs” was ambiguous against the reused code. `s.link` computes a pooled cosine over all clan × pair points after per-length centering; it does not average 42 separate Pearson correlations. The dated clarification reports both.

| Estimand | Exact dates | Include 1992 block | Change | One-sided permutation p |
| --- | ---: | ---: | ---: | ---: |
| #1709 pooled cosine | 0.71869622 | 0.71741670 | −0.00127952 | 0.00416667 both |
| Plan-literal mean of pairwise Pearson r (≥4 common clans per pair) | 0.68406498 | 0.68296198 | −0.00110301 | 0.01805556 both |

Both use six clans, 42 unequal-length pairs and all 720 clan-label permutations. The year-only key is `1992`, one indivisible SH block, adding two cells (lengths 4 and 6; nine calls). Three matched early SH day omissions change the pooled cosine by +0.00073530, −0.00336725 and −0.00041281; their plan-literal changes are +0.00067020, −0.00322247 and −0.00037280. Neither 1992 change exceeds its corresponding control maximum.

Pooled-cosine leave-one-clan-out values on the exact-date baseline range 0.55366589–0.78834145; with the block they range 0.55038712–0.78780801. Omitting RI makes the date-block Δ −0.00327877 pooled and −0.00295402 plan-literal. Only SH contains rows in the ambiguous block. An independent NumPy/pandas implementation matched both estimands, p-values, cells and controls.

Replay: `python3 -I experiments/accent/date-resolution.py PATH_TO_PINNED_S02_V2.csv`. See the [frozen plan and dated clarification](date-resolution-plan.md) and [theory report](../../theories/failed/s02-date-resolution.md).
