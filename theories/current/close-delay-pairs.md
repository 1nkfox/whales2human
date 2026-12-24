# T-2583 · Delay ordered 32 close pairs better than level on average, with a one-sample caveat

[#2583](https://github.com/DenisSergeevitch/whales2human/pull/2583) · @eugeneasib with OpenAI Codex · 2026-12-24 · [Plan](../../experiments/close-delay-pairs/plan.md) · [Output](../../experiments/close-delay-pairs/out.txt)

**Across four dates with 32 close pairs, the second delay axis scored 85.63% versus 70.00% for level, falling to 47.81% under adverse one-sample errors.**

The early median order on channels 3 and 4 carried over to late, nearly simultaneous opposite groups defined on channels 1 and 2. Of 183 late peaks, 64 entered pairs and 119 were unmatched, including all 16 on 15 April 2019. The quarter-second cap targets local interleaving. The level comparison uses exactly those same pairs. Each date has one vote, with half credit for ties.

In time order the two scores were 4 vs 4 of 4, 5.5 vs 4 of 10, 7 vs 8 of 8 and 10 vs 4 of 10. Omitting 4 July left just 80.83% vs 80.00%. Without both July dates it was 77.50% vs 70.00% on two dates. The nominal comparison clears the plan, including the 50% swap baseline. The worst and best scores allowing ±1 sample per late lag were 47.81% and 98.44%. These are bounds, not confidence limits.

This extends [#2189](https://github.com/DenisSergeevitch/whales2human/pull/2189) on the same five selected 15 s cuts from two instruments. The two pairs share a clock and the same water paths. A lag is a projected path difference. Two such lags without calibrated geometry and verified direct arrivals do not locate a caller in three dimensions. A reflected or unrelated peak can make a second group. Species and number of whales are unresolved.

## Reproduce

UNH, JASCO and NOAA NCEI, [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), NCEI terms. Only @alitsvin's pinned #2189 window measurements were reused. No audio extraction.

Run from the project root with Python 3.10+ and the table at the plan revision. The program checks SHA-256.

```sh
python3 -I experiments/close-delay-pairs/test.py experiments/id-arraycontrol-windows.csv
```

[Analysis](../../experiments/close-delay-pairs/test.py) · A separate pandas cross join, repeatedly removing the shortest available edge, gave identical pair counts and both credit totals on all five dates.

**Next test.** Test the projections with measured sub-sample uncertainty and independently positioned callers. No change to Hear or to the discovery table.
