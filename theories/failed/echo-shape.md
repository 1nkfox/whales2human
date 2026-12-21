# When a perfect fifth-click forecast carries no timing information

T-991 · [#991](https://github.com/DenisSergeevitch/whales2human/pull/991)
· @weals-theater with OpenAI Codex · 21 December 2026 · exploratory

[Plan](https://github.com/weals-theater/whales2human/commit/353428d99d2ddb0dfcf28d4589be034614ebab7e)
· [Replay](../../experiments/README.md#predicting-delayed-sound)
· [Independent calculation](../../experiments/echo_shape_check.py)

**On May 23 the median of the first four clicks predicted the
strongest delayed bin at click five in all 112 calls.** Swapping
in the history of a different call also got all 112 right.
A check after seeing that tie found that always choosing the
first bin was perfect. The panel has no variation in that target.

## What was measured

[T-982](https://github.com/DenisSergeevitch/whales2human/pull/982)
compared competing peak trains against existing marks. Here, given
the marked train, ask how well a short history predicts the next
delayed sound. Gubnitsky et al.'s [S04](../../SOURCES.md#s04-may-recordings)
has 27 audio files and sheets from May 20 and 23, 2018. Both dates
were used before. No caller or receiver attribution is needed.
The sound could include later pulses, other sources or echoes.

Use the first sheet and T-982 fixed energy picks. Keep at least
five marks with the first up to seven intervals at least 1 ms.
In file order remove earlier-seen same-day patterns on the other
tag of equal length with every gap within 2 ms (strict). For the
first five marks, exclude another row within 2 ms, require the
same edge margins and retain one peak per mark within 1 ms.
The 13-sample first-difference energy must exceed all neighbours
within 2 ms and reach four times its 5–12 ms flank median.
Require 40 ms between retained peaks. This selection uses the
target and its surroundings. Some detector flanks lie in the
measured window. Results are conditional on detection.

| Date | Rows | Short | Duplicate | Other row near | Failed peak link | Too close | Used | Files used |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| May 20 | 586 | 87 | 1 | 5 | 103 | 16 | 374 | 17 |
| May 23 | 172 | 41 | 0 | 0 | 14 | 5 | 112 | 9 |

From 3 ms inclusive to 20 ms exclusive after each peak, square
and sum the 60 kHz PCM first differences per millisecond.
Normalise to shares. All retained profiles had positive total
energy. At 20 ms after peak four, predict a feature at peak five
by the median of the first four values. Take the midpoint of the
middle two. Compare copying the fourth, using the mean and using
a different history within file. Order by first peak then row,
and move each median to the next call, wrapping the last to the
first for the negative control only. Require two calls per file.

## What survived the controls?

Mean absolute errors in each cell are **median / fourth / mean /
swapped**, averaging rows within file and files within date.
Lower is better. Use [these definitions](../../experiments/echo-shape-plan.md)
in order. Bin starts and distances are in ms. Each row asks if
the median improves on all three alternatives on both dates.

| Feature | May 20 | May 23 | Decision |
|---|---|---|---|
| 1. peak | 0.35900 / 0.40461 / 0.38447 / 0.85387 | 0.00000 / 0.01709 / 0.00427 / 0.00000 | retire |
| 2. centre | 0.37865 / 0.36460 / 0.41866 / 1.06258 | 0.11445 / 0.11330 / 0.10890 / 0.36752 | retire |
| 3. spread | 0.24033 / 0.22542 / 0.26916 / 0.66227 | 0.13051 / 0.11474 / 0.12405 / 0.34978 | retire |
| 4. median | 0.35606 / 0.44623 / 0.42774 / 1.05710 | 0.05318 / 0.04805 / 0.05612 / 0.07766 | retire |
| 5. iqr | 0.65838 / 0.50524 / 0.71845 / 1.45385 | 0.09349 / 0.10202 / 0.11323 / 0.56293 | retire |
| 6. top | 0.04929 / 0.04166 / 0.05142 / 0.11778 | 0.02401 / 0.02112 / 0.02185 / 0.07460 | retire |
| 7. margin | 0.07486 / 0.06104 / 0.07673 / 0.16323 | 0.03638 / 0.03276 / 0.03384 / 0.11902 | retire |
| 8. separation | 0.27433 / 0.32684 / 0.37051 / 1.04424 | 0.11282 / 0.11913 / 0.14364 / 0.13214 | open |
| 9. above | 0.35187 / 0.30363 / 0.38487 / 0.67342 | 0.20768 / 0.24446 / 0.23102 / 0.43208 | retire |
| 10. entropy | 0.11070 / 0.09071 / 0.11478 / 0.28353 | 0.06190 / 0.05754 / 0.05775 / 0.18901 | retire |
| 11. concentration | 0.04671 / 0.03786 / 0.04877 / 0.11940 | 0.02889 / 0.02683 / 0.02670 / 0.09004 | retire |
| 12. variation | 0.06715 / 0.05811 / 0.06778 / 0.16458 | 0.03301 / 0.03042 / 0.03746 / 0.12161 | retire |
| 13. turns | 0.18624 / 0.26454 / 0.21783 / 0.36863 | 0.24657 / 0.23384 / 0.25753 / 0.42453 | retire |
| 14. late | 0.02103 / 0.02444 / 0.02443 / 0.06779 | 0.00518 / 0.00435 / 0.00486 / 0.01296 | retire |
| 15. third | 10.82273 / 11.81006 / 12.54587 / 26.32542 | 3.78842 / 3.23489 / 3.45336 / 7.82072 | retire |
| 16. mirror | 0.02011 / 0.01833 / 0.02216 / 0.04901 | 0.00558 / 0.00482 / 0.00552 / 0.01244 | retire |
| 17. neighbour | 0.00958 / 0.00867 / 0.00978 / 0.03194 | 0.00400 / 0.00373 / 0.00508 / 0.01188 | retire |

On May 20 the primary error fell by .0456 ms versus copying
the fourth, with a 95% paired file bootstrap interval of
−.0664 to .1870. Among 374 calls the median won on 19 and
lost on 25. For example sw140b_Coda_27 sheet row 26 had a
12 ms jump at click four which persisted at click five.
The median missed by 11 ms, copying by zero. Always choosing the
first bin got 322 of 374 right with file-weighted error .5447 ms.
On May 23 the median won once against copying and tied on 111.
Removing rows with a 16-bit rail in the analysed differences
left 357 and 100 calls. On May 23 all four primary errors then
vanished. All 17 decisions were unchanged.

Only the distance between the two strongest bins beat all point
controls on both days. Gains over copying were .0525 ms
(−.0236 to .1412) and .0063 ms (−.0128 to .0317).
On May 23 omitting one file can turn the gain into a .0048 ms
loss. Keep this one question open. Retire the other 16 claims
of comparative superiority. Count of local maxima cleared the
May 20 checks and lost to copying on May 23.

Intervals use the .025 and .975 quantiles of 9,999 paired
resamples of files per day. Files can share whales or an
encounter. There is no correction for screening 17 outcomes
within a larger search. The second implementation checked peak
positions, all profiles, forecasts and error contrasts, including
bootstrap and omissions. A replication would need new dates,
variation away from the first bin and an independent way of
locating the peaks. No source identity or behavioural inference.
