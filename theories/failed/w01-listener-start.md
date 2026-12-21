# T-463 · Does a W01 closing cue make another voice start sooner?

**Retire this forecast.** At the click where [W01](../../discoveries/closing.md)
first sees a long gap, adding that cue did not help predict when the other
annotated voice would start its next coda. On the five development dates
that had scored rows, the date-averaged error **rose** by **0.00556**
log10 units. The fitted effect pointed the **wrong way** on every scored
date: after a closing cue the next start was later, not sooner. **937 of
1,000** within-recording shuffles did at least as well. A matched
comparison went the same way. This does not change W01.

@Serouce · [#463](https://github.com/DenisSergeevitch/whales2human/pull/463)
· [Frozen plan](../../experiments/w01-listener-start-plan.md) at `e32a1e03`
· [Replay](../../experiments/README.md#w01-closing-cue-and-the-next-start).
Exploratory. The seven S01 development dates already supplied the W01
ending counts.

## The idea and its rival

A sperm whale **coda** is a short patterned burst of clicks. W01 says that
once a rapid coda opens a gap of at least 100 ms from click nine onward,
at most two clicks usually remain. If another whale can hear that
slowdown, it might start its next coda sooner than after a comparable
call that has not yet slowed.

The rival is that the other voice's own recent pace, the time already
spent in the caller's coda, and the shared exchange already predict the
next start. Local `Whale` numbers are recording labels, not proven
animals.

The prediction time is the trigger click, not the annotated last click.
The outcome is the other role's next start within 10 s. The baseline
uses only history finished by that click: time since the recipient last
ended, its last start-to-start interval, elapsed time in the caller's
coda, click number and opening pace.

## What was scored

[S01](../../SOURCES.md#s01-dominica-dialogues), one primary tag per
development date. A coda was dropped if another same-day tag had the
same click count and every gap within 2 ms. That screen removed 266 of
2,453 primary-tag rows. `sw114b` then had no W01-eligible call.
`sw119b` lost 75 of 94 rows as disputed views and also had none left.

| Stage | Trigger | Peer |
| --- | ---: | ---: |
| Opportunities | 69 | 712 |
| No other finished role | 5 | 50 |
| Recipient inactive | 8 | 143 |
| Recipient history short | 2 | 14 |
| Recipient already calling | 1 | 0 |
| Recipient still active | 14 | 226 |
| No annotated start within 10 s | 5 | 46 |
| **Scored** | **34** | **233** |

A missing annotated start is unknown, not silence. Two dates,
2014-04-24 and 2014-04-29, contributed no scored rows. The equal-date
average therefore uses the five dates that did.

## Result by date

Leave one date out. Mean absolute error is in log10 seconds. Gain =
baseline − full, so a positive value would favour the closing cue.
The coefficient is the fitted trigger term. A negative coefficient
would mean a sooner start.

| Date | Tag | Scored triggers | Baseline | With cue | Gain | Coefficient |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | sw106a | 3 | 0.63307 | 0.63542 | −0.00234 | +0.05788 |
| 2014-04-24 | sw114b | 0 | — | — | — | — |
| 2014-04-29 | sw119b | 0 | — | — | — | — |
| 2015-03-02 | sw061b | 17 | 0.68781 | 0.70726 | −0.01945 | +0.32436 |
| 2015-03-19 | sw078a | 3 | 0.39763 | 0.40429 | −0.00666 | +0.11799 |
| 2015-03-26 | sw085a | 8 | 0.33045 | 0.32808 | +0.00237 | +0.05422 |
| 2015-03-31 | sw090b | 3 | 0.84778 | 0.84949 | −0.00172 | +0.06262 |
| **Equal scored dates** | | **34** | | | **−0.00556** | **0/5 negative** |

The frozen rule fails if the date-averaged gain is ≤ 0 or the shuffle
*p*-value is > 0.20. Both happened. Support also needed a positive gain
on at least 5 of 7 dates and a negative coefficient in at least 5 folds.
Neither held.

The shuffle median gain was −0.00141 and the 95th percentile was
+0.00549. The observed gain sat below both.

## Matched peers and other checks

For 17 of 34 scored triggers, up to three same-date peers matched on
click number, elapsed time and pace. The equal-date mean of
(peer log latency − trigger log latency) was **−0.24576**. After a
closing cue the next annotated start was later, not sooner. Only
2015-03-02 and 2015-03-26 had a positive matched difference.

Median scored latency was 2.863 s after a trigger and 2.386 s after a
peer. On 2014-04-16 the three trigger medians sat at 6.787 s against
0.323 s for peers. Only 1 of 34 trigger starts fell before the caller's
annotated last click, against 31 of 233 peer starts.

The plan's bound that places every unknown at 10 s still lost:
equal-date gain −0.00384, coefficient positive on every scored date.

Dropping `sw061b` made the remaining four-date MAE gain **+0.00715**,
above that subset's shuffle 95th percentile. The coefficients on those
four folds stayed **positive** (+0.255 to +0.365). A smaller error with
the wrong sign is not the planned sooner-start effect, and the primary
score had already failed.

## Counterexamples

- S01 line 3215, `sw106a`, 2014-04-16: a 23-click role-2 coda triggered
  at click 21. The other role's next annotated start came 7.793 s later.
- S01 line 410, `sw061b`, 2015-03-02: a 19-click role-1 coda triggered
  at click 18. The next role-2 start came 9.591 s later.
- S01 line 1365, `sw078a`, 2015-03-19: a trigger at click 18 was
  followed in 0.104 s. Short cases exist. They did not make the cue
  beat history.

## What this cannot exclude

Roles are local to a recording. One tag cannot measure travel time.
Partial annotation can hide a start. The disputed-view screen removed
both April 2014 tags that might have added dates. A later recording
with identified callers could still test a different listener endpoint.
It would not rescue this rule on these dates.

W01 remains a forecast of how soon an annotated rapid sequence ends.
This test asked a different question: whether that slowdown predicts
another voice's next start.

## Replay

```sh
python3 -I experiments/w01_listener_start.py "$D/S01/sperm-whale-dialogues.csv"
python3 -I experiments/w01_listener_start_check.py "$D/S01/sperm-whale-dialogues.csv"
```

The second script does not import the first. It reproduced the disputed
and eligibility counts, 34/233 scored rows, the five date MAEs and the
matched-comparison sign.

[W01](../../discoveries/closing.md) · [T-189](identity-reply.md) ·
[T-359](recipient-clock.md) · [Plan](../../experiments/w01-listener-start-plan.md)
