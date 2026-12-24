# T-2583 · Delay ordered 32 close pairs better than level on average, with a one-sample caveat

[#2583](https://github.com/DenisSergeevitch/whales2human/pull/2583) · @eugeneasib with OpenAI Codex · 2026-12-24 · [Plan](../../experiments/close-delay-pairs/plan.md) · [Output](../../experiments/close-delay-pairs/out.txt)

**Across four dates with 32 close pairs, the second delay axis scored 85.63% versus 70.00% for level, falling to 47.81% under adverse one-sample errors.**

The early median order on channels 3 and 4 carried over to late, nearly simultaneous opposite groups defined on channels 1 and 2. Of 183 late peaks, 64 entered pairs and 119 were unmatched, including all 16 on 15 April 2019. The quarter-second cap targets local interleaving. The level comparison uses exactly those same pairs. Each date has one vote, with half credit for ties.

In time order the two scores were 4 vs 4 of 4, 5.5 vs 4 of 10, 7 vs 8 of 8 and 10 vs 4 of 10. Omitting 4 July left just 80.83% vs 80.00%. Without both July dates it was 77.50% vs 70.00% on two dates. The nominal comparison clears the plan, including the 50% swap baseline. The worst and best scores allowing ±1 sample per late lag were 47.81% and 98.44%. These are bounds, not confidence limits.

This extends [#2189](https://github.com/DenisSergeevitch/whales2human/pull/2189) on the same five selected 15 s cuts from two instruments. The two pairs share a clock and the same water paths. A lag is a projected path difference. Two such lags without calibrated geometry and verified direct arrivals do not locate a caller in three dimensions. A reflected or unrelated peak can make a second group. Species and number of whales are unresolved.

## Post hoc spatial reconstruction

What directions could actually produce each delay? This additional calculation uses the approximate 0.50 m orthogonal triad in [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) and a plane wave. For the published lag sign (later channel minus earlier channel in each ordered pair), use the two orthonormal axes from receiver 2 to 1 and receiver 4 to 3. They have physical baselines of 0.5√2 m and 0.5 m. The unit vector **toward** the source projects onto each axis as lag in samples times sound speed divided by 16,000 and by its baseline. Call these components p and q. The missing perpendicular component is ±√(1−p²−q²). Both signs survive unless the root vanishes. These directions are local to the instrument and range is unknown.

At 1,500 m/s, 320/366 marks have a unit-vector solution at the reported integer lags. Reprojecting both signs reproduced each input delay. Allowing ±0.5 sample on each baseline brings that to 364/366. The corner of the delay box nearest the origin must lie inside the unit disk for a solution. For 31/32 close pairs both boxes pass and the minimum separation bound across those pairs is 7.60°. This bound uses the shortest distance between the two projection boxes as a lower bound on the three-dimensional chord. With ±1 sample only 28 of the 31 retain a strictly positive lower bound. This contrast partly follows from having selected different first-axis groups.

The nominal geometry is approximate. On 4 July only 43/87 marks fit exactly, but all 87 fit within half a sample. At 1,450 and 1,550 m/s, 364 and 310 marks fit exactly, respectively. These are sensitivity settings, not estimates of local sound speed or proof of direct arrivals. The per-mark output leaves missing components blank for impossible nominal directions.

[Geometry code](../../experiments/close-delay-pairs/directions.py) · [Counts by date and error allowance](../../experiments/close-delay-pairs/directions.txt)

```sh
python3 -I experiments/close-delay-pairs/directions.py experiments/id-arraycontrol-windows.csv new-directions.csv
```

## Reproduce

UNH, JASCO and NOAA NCEI, [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), NCEI terms. Only @alitsvin's pinned #2189 window measurements were reused. No audio extraction.

Run from the project root with Python 3.10+ and the table at the plan revision. The program checks SHA-256.

```sh
python3 -I experiments/close-delay-pairs/test.py experiments/id-arraycontrol-windows.csv
```

[Analysis](../../experiments/close-delay-pairs/test.py) · A separate pandas cross join, repeatedly removing the shortest available edge, gave identical pair counts and both credit totals on all five dates.

**Next test.** Test the projections with measured sub-sample uncertainty and independently positioned callers. No change to Hear or to the discovery table.
