# T-PRNUM · Does a coda with steady pulse spacing draw the tag wearer's next coda sooner?

**Verdict: refuted as frozen (exploratory, reused recordings).** Each click carries a
train of pulses. Seen near the axis of the head, the interval between them (IPI) is
regular, and off-axis it wanders ([Zimmer et al. 2005](../../SOURCES.md#s-oax-off-axis-pulse-structure)).
We asked whether another whale's coda with **steady** pulse spacing (first three IPIs
within 0.09 ms) brings the tag wearer's next coda sooner than an **unsteady** one. It
did not. At the same time since the wearer's own last coda and with the same recent
activity, the hazard ratio for a steady coda in the last 5 s was **0.92** (date
jackknife **0.80–1.05**). The frozen margin was a rise to 1.5×, and the interval
excludes it. Shuffling the steady labels within activity clusters gave a value at least
this high in 84% of 499 shuffles (p_upper 0.84). Adding the cue did not improve
held-out forecasts (−0.00007 nats per wearer start).

Owner @OWNER · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) ·
[frozen plan](../../experiments/ipi-clarity-plan.md) ·
[scorer](../../experiments/ipi_clarity.py) · [checker](../../experiments/ipi_clarity_check.py)

## Independent check

A second script, [ipi_clarity_check.py](../../experiments/ipi_clarity_check.py),
was written from the frozen plan with its own CSV parser, exact `Fraction` times,
selection code and Newton solver. On the first scored version both scripts agreed
exactly on every selection count (1,580 candidates, 998 retained, 955 events, 43
censored, 5 censored at a flagged row), on O_s 374 and E_s 362.118582, on all five
coefficients, the held-out gain and its per-date values, the 14 leave-one-date-out
coefficients, the dominant-date refit, the 499-shuffle null (same mean −0.00834047 and
median −0.00969058, 421 shuffles at or above the observed value, p_upper 0.844,
p_lower 0.158) and on every cue sensitivity. They disagreed in two places, and the plan
text decided each one:

- **Duplicate flags, 457 vs 455 rows.** The checker compared all 40 stored ICI
  columns; the scorer compared only the coda's own n − 1 gaps. The plan's "every stored
  ICI" refers to the coda's gaps, and the S19A convention leaves the zero-filled slots
  past n − 1 out. **The scorer was right**; the checker now uses the first n − 1 gaps
  and flags the same 457 rows. No case changed.
- **Future placebo, HR 1.005 (418 / 367.47) vs 1.007 (417 / 366.73).** The scorer kept
  duplicate-flagged other-voice rows in its feature index. The plan says "flagged rows
  never enter a case or a feature". In the main model this was harmless, because a
  flagged row near a case either excludes it or censors it first. But in the placebo
  window (t, t + 5] a flagged row can end after the censoring point. **The checker was
  right**; the scorer now drops flagged rows from features, and the placebo is
  HR 1.007 (earlier version 1.005). The shuffle pool is unchanged (every rated complete
  other-voice row of the cluster, as planned), so the draws are unchanged.

## Question and explanations

The S19A table stores one IPI per click for every annotated coda, from every voice the
tag heard. On the wearer's own codas (tag on its back) the IPIs agree closely. On other
voices' codas they often do not. If a whale beams a coda toward a listener, the tag on
that listener should record steadier pulses. Here, "steady" means IPI1–IPI3 span at
most 0.09 ms, compared exactly on the stored decimals. That edge lies between grid
steps on both the 1/120 ms and the 1/125 ms grids.

- **Directed coda (H_dir):** the wearer is more likely to start a coda in the 5 s after
  a steady coda ends than after an unsteady one (β_steady > 0).
- **No effect:** once the wearer's own cycle, recent activity and the recent share of
  steady codas are matched, the steadiness of the coda that just ended adds nothing.
- **Strongest rival, distance and recording quality.** A nearby caller or a quiet sea
  also gives steadier pulses. A positive result could not have separated direction from
  distance. The model includes the steady share of the previous minute as a
  segment-quality control.

Caller: an unidentified other voice on the wearer's tag. Recipient: the tag wearer.
Outcome: the start of the wearer's next annotated coda. The model is the stratified
Cox model from our own-cycle test ([#465](https://github.com/DenisSergeevitch/whales2human/pull/465)),
with time measured from the end of the wearer's own last coda and a free baseline per
tag. The new term is the steadiness of the other coda. Covariates at time t: `s` (a
steady other coda ended in (t − 5, t]), `z` (any other coda ended then), `q` (steady
share of other codas ending in (t − 60, t − 5]), `a` (log count of those codas) and `w`
(log count of the wearer's own codas ending in the last 60 s). Only codas that have
**ended** by t enter.

## Data and selection

[S19A](../../SOURCES.md#s19a-retagged-deployment) supplies click times, IPIs and roles
on 23 tag views. [S01](../../SOURCES.md#s01-dominica-dialogues) supplies only the date
of each tag. sw115b, sw133b and sw134a are asserted to fall in 2016. Times are exact
integers and IPIs exact fractions.

| Candidate wearer rows | Count |
| --- | ---: |
| all (including 157 unlabelled rows on sw133b) | 1,580 |
| `Focal` unknown (sw133b) | 157 |
| unknown end (more than 40 clicks) | 2 |
| cross-view duplicate (origin or 60 s history touches a flagged row) | 363 |
| origin inside the 10 s span after an unknown-end other coda | 10 |
| no follow-up | 50 |
| **retained cases** | **998** |

The cases are 998 wearer silence intervals: 955 end in a wearer start and 43 are
censored. Of the censored, 33 reach the 60 s cap or the cluster end, 5 enter a blocked
span, 3 stop at a flagged next wearer coda and 2 at another flagged row.

**Cross-view duplicates (rule 7).** A wearer row and a row on another tag of the same
date are both flagged when they have the same click count and every gap is within 2 ms.
That flags 457 rows (281 wearer, 176 other). The rule excludes **363 cases**. Without it
1,338 would be retained. It also censors **5 follow-ups** at a flagged row (3 of them
the next wearer coda). Flagged rows never enter a feature.

Of the 2,174 complete, unflagged other-voice codas on the tags with wearer labels, all
were rated and 1,412 (64.9%) were steady (earlier draft: 2,341 and 1,540, counting
flagged rows). The share differs by tag, from 11 of 32 on sw119b (earlier draft 12 of
39) to 21 of 22 on sw114b, and by local voice. The scorer prints both tables.

## Result

| At wearer starts (955 events) | Observed | Expected at β = 0 |
| --- | ---: | ---: |
| another coda ended in the last 5 s (z = 1) | 601 | 565.04 |
| a steady one among them (s = 1) | 374 | 362.12 |
| only unsteady ones (z = 1, s = 0) | 227 | 202.92 |

| Model quantity | Value |
| --- | --- |
| β_steady, hazard ratio | −0.0846, **0.919** |
| date jackknife 95% interval | 0.803–1.051 (approx. power at HR 1.5: > 0.99) |
| held-out gain (leave one date out) | −0.00007104 nats per event; positive on 6 of 12 scored dates |
| shuffle p_upper / p_lower (499 within-cluster label shuffles) | 0.844 / 0.158 |
| dominant date 2015-03-02 (sw061b) removed and refitted | HR 0.961 |
| verdict | **refuted** (β_steady ≤ 0 and jackknife upper bound 1.05 < 1.5) |

Other coefficients in the full fit: z +0.225, q −0.224, a +0.126, w −0.185.

| Date | Cases | Events | s = 1 at event | E_s | Gain (nats) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 76 | 72 | 20 | 18.91 | −0.00281 |
| 2014-04-24 | 24 | 23 | 11 | 9.53 | +0.00107 |
| 2014-04-29 | 4 | 2 | 0 | 0.00 | +0.00014 (not scored) |
| 2015-03-02 | 392 | 377 | 167 | 164.52 | +0.00078 |
| 2015-03-19 | 61 | 60 | 24 | 21.30 | −0.00329 |
| 2015-03-26 | 187 | 182 | 68 | 66.03 | +0.00074 |
| 2015-03-31 | 60 | 59 | 18 | 20.14 | −0.00131 |
| 2015-04-01 | 23 | 21 | 12 | 9.06 | −0.01710 |
| 2015-04-07 | 15 | 13 | 8 | 8.80 | −0.00058 |
| 2015-04-10 | 71 | 67 | 20 | 18.05 | +0.00347 |
| 2016-04-12 | 42 | 40 | 11 | 11.06 | +0.00053 |
| 2016-04-24 | 7 | 6 | 4 | 3.95 | +0.00633 (not scored) |
| 2016-05-12 | 19 | 18 | 3 | 5.24 | +0.01188 |
| 2016-05-13 | 17 | 15 | 8 | 5.53 | −0.01228 |

One tag dominates. sw061b (2015-03-02) has 377 of the 955 events and 167 of the 374
steady-cue events. Without it the hazard ratio is 0.96. The leave-one-date-out
coefficients range from −0.110 to −0.040, so every refit stays below zero. Per-tag
counts are in the scorer output.

## Sensitivity and placebo (not used for the verdict)

| Variant | HR steady | s = 1 at event / E_s |
| --- | ---: | ---: |
| edge 0.05 ms | 0.951 | 284 / 273.95 |
| edge 0.20 ms | 0.918 | 463 / 442.82 |
| cue window 2 s instead of 5 s | 0.796 | 80 / 101.78 |
| codas overlapping a wearer coda treated as unrated (670 rows) | 0.724 | 147 / 165.25 |
| without sw061b | 0.961 | 207 / 197.60 |
| future placebo: steady coda ending in (t, t + 5] | 1.007 (earlier version 1.005) | 417 / 366.73 (earlier 418 / 367.47) |

None of the cue variants goes in the predicted direction. Two variants lean the other way. In the
first 2 s after a steady coda the wearer started less often (HR 0.80), and so it did
when codas overlapping the wearer's own were set aside (HR 0.72). These are unplanned
readings with no null test, so they are leads, not findings. They fit the reply shortage
after other codas ([own-cycle test](https://github.com/DenisSergeevitch/whales2human/pull/465))
being deeper after steady codas. That would be consistent with nearer or more directed
callers holding the wearer back for a moment, but nothing here identifies a cause. The
future placebo gave no steadiness effect (HR 1.00). Any other coda ending in the next
5 s went with a wearer start (β 0.41), as expected when codas cluster in bouts.

## What this does and does not show

On these tags, steady pulse spacing in another whale's coda does not forecast a sooner
coda from the tag wearer beyond its own cycle and the recent activity. A rise of 1.5× or
more is excluded. The rule was frozen before any cue–outcome association was computed.
The recordings were used in many earlier tests, so this is a re-analysis, not a
replication.

Limits:

- Steadiness is a measurement property of one annotated IPI per click. It can reflect
  direction, distance, noise, overlap or annotation effort. The off-axis premise comes
  from usual clicks, which are far more directional than codas. A weak beam would make
  this cue uninformative about direction, and that alone could explain a null.
- Other voices are not identified, and a tag hearing a coda does not show that the
  wearer attended to it.
- "No annotated wearer start" is not silence. Follow-up stops at cluster ends and at
  flagged or unknown-end rows.
- Cases are silence intervals, not animals. 39% of events come from sw061b.

**Next decisive test:** recordings with localized callers and known head orientation
(for example multi-tag or array recordings with acoustic bearing). Direction and
distance could then be separated, and the planned direction checked with a measured
angle rather than a pulse-quality proxy.

## Reproduce

```sh
python3 -I experiments/ipi_clarity.py --test
python3 -I experiments/ipi_clarity.py "$D" --permutations 499 --procs 3
python3 -I experiments/ipi_clarity_check.py "$D" --permutations 499
```

See [experiments/README.md](../../experiments/README.md#steady-pulses-and-reply) for the
expected output. The scorer prints every number on this page.
