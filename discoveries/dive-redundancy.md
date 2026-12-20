# W02 redundancy · The fast-opening cue is mostly redundant with prior descent

**Track T-224** · parent [W02](dive.md) · owner @Serouce · [PR #224](https://github.com/DenisSergeevitch/whales2human/pull/224)
Related: [F04](../theories/failed/dive-state.md) (failed transfer),
[F02](../theories/failed/descent-command.md) (late cue cannot establish initiation).
Input: the published derived [dive-events.csv](../experiments/dive-events.csv)
(45 events with fast / descending / away decisions).

## One sentence

The W02 fast-opening acoustic cue is **~89% redundant** with the prior-descent cue:
they agree on 40/45 events, the fast cue's unique contribution is just 2 events (net
−1 versus motion), and on the 5 discordant pairs the difference is statistically
indistinguishable from zero (exact McNemar p = 1.0).

## Why this matters

[W02](dive.md) reports that after a fast five-click opening the tagged caller stayed
below 10 m for ≥20 min on 19/20 trips (vs 2/25 slower), but notes "earlier swimming
speed predicted the outcome just as well" (sound 42/45, movement 43/45). That rival
is stated qualitatively. This page decomposes the shared vs unique predictive value
formally.

## What was done

Replay dive.py's report from the 45 derived decisions (unchanged: fast = fifth click
< 0.5 s from first; descending = prior downward speed ≥ 0.9 m/s; away = ≥20 min to next
sustained top-10 m visit). Build the joint (fast, descending) table with away rates,
decompose correct predictions into both / fast-only / descending-only / neither,
compute the agreement rate, and run an exact binomial McNemar test on the discordant
pairs. Reproduce the within-tag hypergeometric expectation and whole-date sign-flip
tail. The tagged caller about itself; **no recipient claim**. Reused launch events →
exploratory reanalysis, not replication.

## Results

### Launch reproduction (guard)

45 events; sound **42**, movement **43**, within-tag expectation **26.24**;
assignments reaching 42: 204/205,752,960; whole-date sign-flip tail 1/32. All exact.

### Joint table

| fast | descending | n | away | away rate |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 23 | 0 | 0.000 |
| 0 | 1 | 2 | 2 | 1.000 |
| 1 | 0 | 3 | 2 | 0.667 |
| 1 | 1 | 17 | 17 | 1.000 |

The agreement cells are perfectly predictive: when both say "dive" (17 events) all
are long dives; when both say "no" (23 events) none are. All uncertainty lives in the
5 discordant events.

### Redundancy decomposition

- **Both correct: 40** (23 + 17).
- **Fast-only correct: 2** (rows 232, 2472 — fast says dive, descent says no, away).
- **Descending-only correct: 3** (rows 514, 1197, 2552).
- **Neither: 0.**
- **Agreement (fast == descending): 40/45 = 0.889.**
- Fast net unique value (fast-only − descending-only) = **−1**.

### Discordant test

Exact two-sided McNemar/binomial on 5 discordant pairs (fast 2 vs descent 3):
**p = 1.0**. The fast cue's unique contribution is not distinguishable from zero; if
anything motion is slightly better.

## Descriptive verdict: largely redundant

Agreement ≥ 0.80, net unique value ≤ 0, McNemar p ≥ 0.05 → **largely redundant**.
The fast opening carries almost no predictive information beyond the caller's own
prior descent. This quantifies W02's motion-rival note: the acoustic association is
real (42/45 vs 26.24 within-tag expectation) but is mostly shared with a simple
movement cue, and adds nothing significant on its own.

## What this changes, and what it does not

- **Quantifies W02's rival.** The fast cue is ~89% redundant with prior descent; its
  unique contribution (2 events) is not significant. W02's caller association stands,
  but the acoustic cue is not independently informative here.
- **Does not establish signaling.** A redundant cue is consistent with the caller's
  own behavior driving both the sound and the dive; it does not show the sound
  announces anything to a recipient ([T01](../theories/current/dive-intention.md),
  F02, F05).
- **Small sample.** 45 events, 7 development dates, 5 discordant pairs — the McNemar
  test has little power; "not distinguishable from zero" is not "proven zero".

## Strongest remaining rivals

The caller's own movement drives both the fast opening and the dive (common cause);
retrospective role assignment; the 45 events are a selected launch sample. Independent
paired tags with verified arrivals and both histories are required (T01).

## Reproduce

Standard library only; the input CSV is already in the repo. See
[experiments/README.md](../experiments/README.md#w02-redundancy).

```sh
python3 -I experiments/w02_redundancy.py --csv experiments/w02-redundancy-joint.csv
python3 -I experiments/w02_redundancy_check.py
```

The first prints `launch guard PASS` (sound 42, movement 43, within-tag 26.24), the
joint table, redundancy (both 40, fast-only 2, descending-only 3, neither 0,
agreement 0.889), McNemar p = 1.0 and `DESCRIPTIVE verdict: largely redundant`. The
second (own convolution and binomial) prints `OK: independent recount agrees on every
decisive count.`
