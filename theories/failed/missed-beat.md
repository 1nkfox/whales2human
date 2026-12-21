# T-604 · Does one role missing its beat warn of another miss?

@weals-theater with OpenAI Codex · [#604](https://github.com/DenisSergeevitch/whales2human/pull/604)
· [Shared rhythm](../current/shared-rhythm.md) · 2026-12-21 · exploratory

**Retire the alert.** On development, B broke its recent pace on 27
of 63 occasions when A had broken its own, against 33 of 218 otherwise.
But a similar difference was visible before A started. The forecast
saved too little across dates and made later predictions worse.

## A decision halfway through B's expected interval

Suppose B most recently called four seconds apart. Two seconds after
its last start, predict whether its next start will fall outside three
to five seconds from that start. If another role A has just missed
its own 75–125% window, double B's odds of missing. **An early A and
a late B also count.** This asks about loss of precision in either
direction. [#178](https://github.com/DenisSergeevitch/whales2human/pull/178)
tests cue phase, [#376](https://github.com/DenisSergeevitch/whales2human/pull/376)
shifts the predicted time in the same direction, and
[#569](https://github.com/DenisSergeevitch/whales2human/pull/569) predicts
reversed overlap. Here both forecasts already know when A started.

The [plan](../../experiments/missed-beat-plan.md) uses local Whale
numbers in [S19A](../../SOURCES.md#s19a-retagged-deployment), Assayag
et al.'s annotations of Dominica Sperm Whale Project recordings. One
tag per date, one excerpt at a time. B can be any role. At the decision
there must have been exactly one marked start since B's, from A, and
no return by B. Each role needs two previous start intervals of 0.5–8 s,
including the one just completed. Exclude tied histories and stop 30 s
before known tag releases. The target is the first new B start, even
if others intervene. Score only a unique return at least 100 ms after
the decision and within 12 s of B's start. Observability is known only
later. Missing annotations cannot establish silence.

History uses the 25 nearest cases from the other development dates,
then all development dates for the later panel. Match B's pace, its
signed and absolute changes, A's current pace, A's position in B's
cycle and the recent number of other starts. Predict (misses + 1)/27.
Compare with doubling these odds only on A misses. Use squared
probability error (Brier), lower is better. Average within date then
equally across dates.

## The raw difference was already present

| Set | A early · B misses | A on time · B misses | A late · B misses | B missed **before** A, alert vs no alert |
| --- | ---: | ---: | ---: | ---: |
| Development | 11/31 | 33/218 | 16/32 | 25/63 vs 29/218 |
| Later | 0/5 | 8/53 | 2/3 | 6/8 vs 3/53 |

The [backward check](../../experiments/missed-beat-checks.md), added
after development and fixed before later replay, compares B's two
preceding intervals. On five development dates with both alert states,
the equal-date excess miss rate was 2.66 percentage points before A
and 4.67 after. On three later dates it was 52.78 points before and
1.19 after. B's preceding interval sets the decision time and the
sample. Shared activity, selection and missed annotations could all
account for apparent timing changes.

| Date tag | Scored | A alerts | B misses | History | Alert | Saved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| sw106a | 1 | 0 | 0 | .02195 | .02195 | 0 |
| sw114b | 8 | 0 | 1 | .11986 | .11986 | 0 |
| sw119a | 6 | 2 | 3 | .24851 | .25374 | −.00523 |
| sw061b | 166 | 43 | 41 | .17768 | .16411 | +.01357 |
| sw078a | 15 | 2 | 3 | .16900 | .17637 | −.00737 |
| sw085a | 62 | 13 | 9 | .11560 | .10958 | +.00602 |
| sw090a | 23 | 3 | 3 | .11296 | .10795 | +.00501 |
| Development | 281 | 63 | 60 | .13794 | .13622 | +.00172 |
| sw091a | 16 | 4 | 5 | .17301 | .16030 | +.01271 |
| sw097a | 7 | 0 | 1 | .13776 | .13776 | 0 |
| sw100b | 17 | 3 | 1 | .08803 | .10964 | −.02160 |
| sw103a | 8 | 1 | 1 | .12209 | .12255 | −.00047 |
| sw115b | 3 | 0 | 0 | .00960 | .00960 | 0 |
| sw133a | 6 | 0 | 1 | .15638 | .15638 | 0 |
| sw134a | 4 | 0 | 1 | .18827 | .18827 | 0 |
| Later | 61 | 8 | 10 | .12502 | .12636 | −.00134 |

Support exceeded 40 returns over four dates and ten per alert state.
The gain missed .005. Even the best multiplier on the planned grid
saved .00172 at 1.95, and later the best was 1 (no change). At the .5
probability threshold, the number of correct predictions rose from 217 to 219 and 51 to 52. Predicting
no miss every time gives 221 and 51. Probability error was primary.

- Pooling rows saved .00925 on development and cost .00275 later.
  Removing one date from scoring gave −.00026 to +.00323 and −.00368
  to +.00204, respectively. The development loss occurs without sw061b.
  Also removing each development date from training and refitting gave
  +.00042 to +.00329. No omission reached the target.
- Expected losses over all cyclic alert shifts within excerpt and
  ordered roles were .13799 and .12603. Relocating the same number
  randomly within each date gave .13521 and .12502, beating the alert
  both times. Doubling odds everywhere gave .14295 and .12867. Including
  A's absolute log change in neighbor distance gave .13575 and .12208.
- At B row 122, A row 123 stretched its period from 5.0016 to 6.6228 s.
  B came back **early**, in 3.6886 s after 6.5419. Increasing the
  miss probability from .148 to .258 helped. At B row 3008, A row
  3009 stretched from 3.9087 to 5.5001 s. B returned in 7.4001 s
  after 7.4696. Raising .556 to .714 increased error from .309 to .510.

## Can role assignments explain the gain?

Each row below filters the original predictions separately. Positive
values mean equal-date error saved. The second column in each panel
is the number of scored forecasts.

| Audit | Dev gain | N | Later gain | N |
| --- | ---: | ---: | ---: | ---: |
| No reused marks | −.00048 | 113 | −.00215 | 25 |
| Distinct stable Focal values | +.00220 | 219 | −.00135 | 57 |
| Only two roles in history through decision | +.00266 | 212 | −.00141 | 59 |
| No intervening onset before B returns | +.00182 | 204 | −.00173 | 45 |
| No cross-tag disputes | +.00685 | 255 | +.00013 | 48 |
| Pulse separation and B return nearer B | +.00514 | 138 | +.00405 | 35 |
| Focal, two roles, no dispute and pulse check | +.01910 | 49 | +.02160 | 27 |

The last row looks promising but uses the **future return's** pulse
spacing, contains only eight and four alerts and loses to doubling
everywhere later (.23436 vs .23154). After both panels we removed the
return pulse requirement. Median positive pulse intervals of A and B
over .10 ms apart gave +.00426 on 172 and +.00175 on 43. Using just
first pulse intervals in each role's previous coda gave +.00272 on 165
and −.00504 on 43. Pulse spacing cannot identify an individual.

A dispute means any of seven marks matches another tag on that date in
click count with every interval within 2 ms. Removing these cases from
training too saved .00691 and .00096. Incomplete intervals limit this
screen. Local assignments may mix animals, or split one animal across
roles. Onsets can overlap continuing clicks. Sound paths, propagation
delays and hearing remain unverified. No addressee or causal response
can be inferred.

## Coverage and verification

Sequential exclusions from 2,462 development and 609 later marks were
missing B history 379/177, B intervals or release 576/86, ties 22/18,
B already back 16/3, zero other starts 923/230, multiple 60/2,
missing A history 102/13 and A intervals 58/7. Of 326/73 issued,
45/10 lacked a timely return and 0/2 returned too early or tied.
Zero, one and two intervening starts occurred 204, 69 and 8 times in
development and 45, 15 and 1 later. Scored cases use 36/18 excerpts,
1022/236 distinct marks and 5594/1338 reported clicks. The number of
independent encounters is unknown.

Codex designed and ran the [analysis](../../experiments/missed_beat.py).
A separate traversal of consecutive B quadruples using decimal timings
and vectorized distances reproduced all 342 choices, flags and losses
to rounding. It caught a counting error. The first version inferred
5524 development clicks from complete gaps, undercounting source rows
110, 396 and 1637. We now sum nClicks. All forecasts are unchanged.
[Replay and misses](../../experiments/README.md#two-sided-timing-misses).

Next test prior pulse separation on localized pairs with both alert
states across dates. Match the recipient's previous irregularity and
activity before attributing a miss to a new arrival.
