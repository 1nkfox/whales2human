# T-2553 · After a non-wearer W01 cue, does the tagged whale start sooner?

**Evidence gap, and the scored rows do not show a sooner start.** The
[plan](../../experiments/w01-focal-listener-plan.md) asked whether a
[W01](../../discoveries/closing.md) closing cue on a non-wearer coda
(`Focal` = 0) forecasts that the tag wearer starts its next coda sooner.
The frozen floor required 24 scored triggers. Only **17** remained on
five development dates. That is an evidence gap. On those 17 rows the
date-averaged error still **rose** by **0.02164** log10 units. The later
S19A dates had **0** scored triggers.

This is the identified-listener follow-up named by
[T-463](w01-listener-start.md). It does not reopen T-463 and does not
change W01.

@Serouce · [#2553](https://github.com/DenisSergeevitch/whales2human/pull/2553)
· [Frozen plan](../../experiments/w01-focal-listener-plan.md) at `f5e17af37`
· [Replay](../../experiments/README.md#w01-focal-cue-and-the-wearers-next-start).
Exploratory. S19A reannotates the same Dominica deployments as S01 and
T-463.

## The idea and its rival

A sperm whale **coda** is a short patterned burst of clicks. W01 says
that once a rapid coda opens a gap of at least 100 ms from click nine
onward, at most two clicks usually remain. T-463 asked whether another
S01 role starts sooner after that trigger. Local `Whale` numbers are
recording labels. This test keeps the same clock and asks the question
of the tag wearer, using S19A `Focal`.

The rival is that the wearer's own recent pace, the time already spent
in the caller's coda, and the shared exchange already predict the next
start. `Focal` is an annotation role, not proof that the tagged whale
heard the call.

The prediction time is the trigger click. The outcome is the wearer's
next start within 10 s. The baseline uses only history finished by that
click: time since the wearer last ended, its last start-to-start
interval, elapsed time in the caller's coda, click number and opening
pace.

## What was scored

[S19A](../../SOURCES.md#s19a-retagged-deployment), every tag on the
seven development dates except `sw133b`, whose `Focal` field is empty.
A coda was dropped if another same-day tag had the same click count and
every gap within 2 ms. That screen removed 329 non-wearer calls.

| Stage | Trigger | Peer |
| --- | ---: | ---: |
| Opportunities | 36 | 421 |
| No finished wearer coda | 2 | 23 |
| Wearer inactive | 8 | 134 |
| Wearer history short | 0 | 1 |
| Wearer already calling | 0 | 0 |
| Wearer still active | 7 | 121 |
| No annotated start within 10 s | 2 | 30 |
| **Scored** | **17** | **112** |

A missing annotated start is unknown, not silence. Two dates,
2014-04-24 and 2014-04-29, contributed no scored rows. The equal-date
average therefore uses the five dates that did. The 112 peer rows come
from **16** calls.

## Result by date

Leave one date out. Mean absolute error is in log10 seconds. Gain =
baseline − full, so a positive value would favour the closing cue.
The coefficient is the fitted trigger term. A negative coefficient
would mean a sooner start.

| Date | Scored triggers | Baseline | With cue | Gain | Coefficient |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 4 | 1.07526 | 1.08142 | −0.00616 | −0.11905 |
| 2014-04-24 | 0 | — | — | — | — |
| 2014-04-29 | 0 | — | — | — | — |
| 2015-03-02 | 1 | 0.90598 | 0.95616 | −0.05017 | +0.35101 |
| 2015-03-19 | 2 | 0.37494 | 0.41964 | −0.04470 | +0.24281 |
| 2015-03-26 | 8 | 0.36467 | 0.36443 | +0.00025 | +0.07664 |
| 2015-03-31 | 2 | 0.71100 | 0.71840 | −0.00740 | +0.11776 |
| **Equal scored dates** | **17** | | | **−0.02164** | **1/5 negative** |

The planned verdict is **evidence gap**, because 17 scored triggers sit
below the floor of 24 and only two dates have at least three scored
triggers. The descriptive scores would also have failed a larger
sample: the date-averaged gain is ≤ 0, and the shuffle *p*-value is
1.000.

The shuffle median gain was −0.00144 and the 95th percentile was
+0.01133. The observed gain sat below both.

## Matched peers and other checks

For 6 of 17 scored triggers, up to three same-date peers matched on
click number, elapsed time and pace. The equal-date mean of
(peer log latency − trigger log latency) was **+0.22861**. That matched
comparison is positive, but it uses two dates only: 2014-04-16 is
−0.11156 and 2015-03-26 is +0.56879. Eleven triggers had no matched
peer. A positive matched difference on two dates does not fill the
sample floor.

Median scored latency was 2.922 s after a trigger and 1.057 s after a
peer. Five of 17 trigger starts fell within 2 s, against 70 of 112
peer starts. One of 17 trigger starts fell before the caller's
annotated last click, against 29 of 112 peer starts.

The plan's bound that places every unknown at 10 s still lost:
equal-date gain −0.01095.

Dropping 2015-03-02 made the remaining four-date MAE gain **+0.00475**,
below that subset's shuffle 95th percentile of +0.00939. The planned
rule does not treat that subset as a pass.

The secondary Brier score for a start within 2 s uses a
leave-one-date-out rate model. Pooled error fell from 0.26432 to
0.25412. Equal-date error fell from 0.26049 to 0.25234. The plan kept
this score out of the verdict.

## Later dates

The frozen later panel had 11 trigger opportunities and **0** scored
triggers. Two had no wearer start within 10 s, two were inactive, one
lacked history and six found the wearer still calling. Forty-one peer
rows were scored. The plan reports coverage only when fewer than eight
later triggers are scored.

## Case audit after the score

These checks were not part of the frozen verdict.

The 17 scored triggers sit on five tags. Their median trigger click is
**18**. Only **1 of 17** fired at click nine, line 3327 on `sw106a`.
The other sixteen fired at clicks 17 to 23. Eight of the 17 are on
`sw085a` on 2015-03-26. Four are on `sw106a` on 2014-04-16, and three
of those four have latencies of 6.8 to 7.8 s.

Line 1349 on `sw078a` is the shortest scored trigger latency, 0.104 s
at click 18. Line 2305 on `sw090b` is the longest, 7.845 s at click 20.

## Limits

`Focal` can mis-assign a coda. One tag cannot measure travel time.
Partial annotation can hide a start. S19A and S01 describe the same
deployments, so this is not independent of T-463. The 17 triggers are
not 17 independent encounters. A later recording with identified
callers and continuous coverage could still test a different listener
endpoint. It would not rescue this rule on these dates.

W01 remains a forecast of how soon an annotated rapid sequence ends.

## Replay

```sh
python3 -I experiments/w01_focal_listener.py "$D/S19A/retagged.csv"
python3 -I experiments/w01_focal_listener_check.py "$D/S19A/retagged.csv"
```

The second script does not import the first. It reproduced the disputed
and opportunity counts, 17/112 scored rows, the five date MAEs and the
matched-comparison sign.
