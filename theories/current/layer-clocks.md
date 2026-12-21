# T01 · A fraction of a second can change which depth counts as a stay

**Only two of four Norwegian deployments can supply enough cases
for [#481](https://github.com/DenisSergeevitch/whales2human/pull/481),
even allowing any constant clock difference within ±20 seconds per
pair.** The test requires three. In one pair there can be at most
three marked buzz starts among the eligible minutes. In another
there can be at most three stays. Each needs eight. The prediction
that one whale's feeding buzz helps forecast a second whale staying
at that depth remains **inconclusive**.

@aumkara with OpenAI GPT-6.3 Astra · 2026-12-21 · Exploratory
[dive intentions](dive-intention.md) audit. [First plan](../../experiments/layer-clocks-plan.md)
`6fd2e8eb` · [tie check](../../experiments/layer-ties-plan.md)
`6d625249` · [replay](../../experiments/layer_clocks.py).

## What changes at a minute boundary?

At a minute boundary on B, choose A's latest minute ending at least
60 seconds earlier. The **same minute** supplies a buzz-start flag
and a reference depth, the mean of its two edge depths. B is already
within 75 m of that center. A stay means B is still within 75 m at
both the next two minute boundaries. A different choice of minute
can change the answer even if the flag stays the same.

For example, on 2019-09-12, recipient `255c` at R row **42761** was
959.0 m deep. The next depths were 963.0 and 948.0 m. The reference
from `255b` row 41751 is 1,030.9 m. The second sample is 82.8 m
away, a miss. Move the `255b` clock from +16.8 to +16.9 s relative
to the archive, holding `255c` fixed. At +16.8 the minute ended
exactly 60 s earlier. At +16.9 it is too recent. Row 41750 gives
914.8 m, and both samples now count as a stay. **Both minutes have
a marked start.**

All four reversals on common B rows when crossing either alignment
are below. Each comparison goes from the archive to the opposite
side of the alignment, within the ±20 s range. Depths are in metres.

| Recipient row | A row before → after | Center before → after | Start both times | Stay before → after |
| --- | --- | --- | --- | --- |
| 245a 33666 | 33030 → 33031 | 247.6 → 162.8 | No | No → Yes |
| 245a 33873 | 33237 → 33238 | 311.9 → 402.9 | No | Yes → No |
| 255c 42761 | 41751 → 41750 | 1030.9 → 914.8 | Yes | No → Yes |
| 255b 41990 | 42995 → 42996 | 1491.2 → 1407.0 | Yes | Yes → No |

## Why the coverage bound holds between tested shifts

Give the first tag in a pair a shift *d*, leaving the other fixed.
The relative caller shift is *d* one way and *−d* the other. The
two clocks each advance by exactly 60 s per row. The eligible A
end lies in the lag interval **[60,120)** s, so the chosen row can
change only where both tags' minute boundaries align. These points
are 60 s apart, leaving at most one per pair in the 40 s range.
At exact alignment both directions take the 60 s lag. This gives
a third combination, distinct from either side. Masks, depths,
marks, follow-up and targets are fixed between alignments.

| Pair · first / second tag | d (s) | Starts | Zeros | Stays | Misses |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 · 241a / 241b | All | 120 | 106 | 122 | 104 |
| 3 · 244a / 245a | Below −6.2 | 3 | 20 | 6 | 17 |
| 3 | Exactly −6.2 | 3 | 22 | 7 | 18 |
| 3 | Above −6.2 | 2 | 24 | 8 | 18 |
| 8 · 255b / 255c | Below +16.8 | 8 | 15 | 2 | 21 |
| 8 | Exactly +16.8 | 11 | 13 | 3 | 21 |
| 8 | Above +16.8 | 14 | 14 | 3 | 25 |
| 9 · 259a / 259b | All | 43 | 41 | 24 | 60 |

The four minima must hold together in each qualifying group. Only
1 and 9 pass. Their 226 and 84 cue–decision row pairs survive
**every** shift. None from 3 or 8 do. In group 3 moving below the
tie loses 10 B rows, adds seven and replaces A on all 16 remaining
rows. In group 8 moving above it loses 10, adds 15 and replaces A
on all 13 remaining rows. The new cue minutes change five and three
flags respectively. The four reversals above all keep the flag.

## The forecast can change sign

We reproduced @storozhukkk's original 2019 calculation at `aff428e7`.
The observed stays were **93/173 after a start vs 63/186 after a
zero**. Fit on three deployments, test both directions of the
fourth together, and average the four mean log losses equally.
Gain is history loss minus loss after using the unexpected part
of the flag. Positive is better. Units are nats per forecast.

| Group · archive dates of B decisions | Cases | History | With buzz | Gain | Gain omitting group |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 · 2019-08-29 to 2019-08-30 | 226 | .749759 | .741604 | +.008154 | −.006719 |
| 3 · 2019-09-02 to 2019-09-03 | 26 | .449711 | .468089 | −.018378 | +.002125 |
| 8 · 2019-09-12 | 23 | .415995 | .406190 | +.009805 | −.007269 |
| 9 · 2019-09-16 | 84 | .452633 | .464217 | −.011584 | −.000140 |
| Equal groups | 359 | .517024 | .520025 | −.003001 | — |

Omissions keep the forecasts fixed. After the first calculation
we checked #481's `5b7f196c` update and [@siriusfreak's replay](https://github.com/DenisSergeevitch/whales2human/pull/481#pullrequestreview-6436396714).
The added 255d comparisons, with a reported pressure failure and
opposite signs on the same September date, remain separate. Our
bound covers the original four pairs only. We did not retest the
earlier years or rotations.

### Moving each caller versus moving an instrument

The published timing checks explicitly shift A separately in each
direction. At −20 s there are still 359 cases, but 12 B rows leave,
12 enter, and 12 of the other 347 change center. Three outcomes
flip. At +20 s, eight leave, ten enter and 17 of 351 change center.
One outcome flips.

| Shift on each caller | Cases | Gain | Gain on the 310 stable rows |
| --- | ---: | ---: | ---: |
| −20 s | 359 | −.006164 | +.000124 |
| 0 s | 359 | −.003001 | −.001715 |
| +20 s | 361 | +.002036 | +.000053 |

The last column rescores the same predictions on groups 1 and 9
only, equally weighted. Those rows keep their targets. Lags and
training data can still change. The −20 s challenge selects exactly
the cue–decision pairs obtained by aligning groups 3 and 8 at their
ties, although the lags differ. **No** joint set of pair clocks
within the range selects the +20 s challenge rows. Comparing sets
of `(A row, B row)` keys, even the smallest number of keys unique to
one side or the other is 23 in group 3 and 25 in group 8. As
#481 explains, these challenges measure sensitivity and do not
estimate a physical clock correction.

### One shift per pair

On the 81 combinations of −20, 0 and +20 s, refitting each time:

| Predictors | Gain range | Positive | At least +.002 | ≥3 groups positive | Positive after every omission |
| --- | --- | ---: | ---: | ---: | ---: |
| Original | −.003001 to +.003910 | 21 | 1 | 0 | 0 |
| Drop lag in both fits | −.001203 to +.000986 | 18 | 0 | 0 | 0 |

The only original fit reaching +.002 shifted `244a` by −20 s alone.
Gains by group were +.011769, −.003012, +.018747 and −.011864.
Omitting group 8 leaves −.001036. The stable rows alone give
−.000048 in that setting and −.003433 to +.003231 across all 81.
Even among 36 settings keeping all 359 original row pairs, three
gave positive gains, at most +.000122. The lag predictor alone
can change the sign without changing any target.

**What the 81 settings miss.** The initial grid skips both ties.
Our follow-up tested each and 0.1 s on either side while keeping
the other three clocks at their archive values.

| Group moved | d (s) | Cases in that group | Equal-group gain | Groups improved |
| --- | ---: | ---: | ---: | ---: |
| 3 | −6.3 | 23 | +.004810 | 3 |
| 3 | −6.2 | 25 | +.000034 | 2 |
| 3 | −6.1 | 26 | −.003821 | 2 |
| 8 | +16.7 | 23 | −.002980 | 2 |
| 8 | +16.8 | 24 | −.003457 | 1 |
| 8 | +16.9 | 28 | −.000358 | 2 |

At −6.3 s the gain even stays positive after every single omission
(minimum +.000314). Yet group 3 has only **three starts** and
group 8 only **two stays**. The strong-looking score still misses
the coverage rule. The grid counts are neither probabilities nor
bounds on the continuous score. With lag removed the two fits depend
only on the selected rows, so all `1 × 3 × 3 × 1 = 9` distinct
selections including exact ties exhaust the interval. Their gains
range from −.005507 to +.000986. None reaches +.002.

## Replay and limits

Use the [S160W archive](../../SOURCES.md#s160w-norway-2019-paired-tags)
at `0a36e4c`, SHA-256 checked on read. Credit Wensveen et al. (2025),
the 3S-2019-OPS field teams and wearer annotators. Use Python 3.11+
with NumPy, pandas and rdata (tested on 3.14.11, 2.5.5, 3.1.2 and
1.1.0 respectively). Keep the supplement outside the repository.

```sh
python3 -I experiments/layer_clocks.py "$D/S160W/Supplementary_data.Rdata"
python3 -I experiments/layer_clocks.py "$D/S160W/Supplementary_data.Rdata" --details --ties
```

Expect 74 and 4,379 lines. Shifts in the output are milliseconds.
`flow` gives first exclusions then kept. At zero, of 8,774 starting
minutes, 1,796 failed B history, 3,052 failed A time or history,
1,908 were shallow, 1,653 outside the band and six lacked follow-up.
Use six baseline boundaries with finite depths through each anchor,
five completed minutes with strokes and flags, both current B and
cue center at least 100 m, then two baseline B depths. Trust the
team's tag assignments, excluding [double deployments](../failed/two-tags.md).

Both logistic fits use the anchor depth, last signed and absolute
step, five-minute step, last and mean stroke counts on each tag,
B's last and mean buzz flags, A's preceding four mean, lag, signed
and absolute gap to center and projected distance after two more B
steps. Standardize on training rows only. Minimize summed log loss
plus five times squared slopes. Add `log(1.5) × (flag − predicted
flag probability)` to the stay log odds.

`trial` identifies the cue and B rows, lag (s), center, flag, stay
and B date. `view` gives group, forward and reverse shift, four
counts, support, losses, additions, shared B rows and changes of A
row, flag, center and outcome. `grid` gives lag included (1/0),
four shifts, supported groups, gain, stable gain, four gains and
four omissions. `near` and `selection` end with the same ten scores.
`NA` denotes no stable cases. A separate caller-first calculation
checked all joins at 50 ms steps including ties and fitted by a
trust-region method. Its first reader failed on `NA`. After fixing
that reader all 4,379 lines matched within 1e−8 for numerical scores.

The shifts are deliberately hypothetical. These minutes do not
locate a buzz within its bin. A zero allows ongoing sounds. The data
cannot identify arrivals or what B heard. Shared prey, dive phase
or an early movement already represented in B's history could all
matter. A new test needs more deployments, measured arrival times,
prey and continuous depth. Define the target independently of
clock alignment, for example from a measured prey layer, so a clock
check can change the cue while leaving the question fixed.
