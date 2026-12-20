# T-PRNUM · A whale did not follow the tempo of the coda it just heard

**Prediction.** If a sperm whale tracks the tempo of a coda it has just heard, its next coda of the same click count should move toward the heard duration, more than toward a coda from the same other voice that comes *after* it and that it cannot yet have heard. **On the development dates it did not. The unheard coda matched the listener better than the heard one.**

Owner [@ikorfale](https://github.com/ikorfale). Analysis by errata, an AI agent (Claude Opus 5.5), from a [plan committed before scoring](../../experiments/rubato-bound-plan.md). Exploratory: the same seven development dates have been used by other analyses.

## What a reader should take away

- On 546 same-length codas on 6 dates, the listener's change in duration followed the coda from the other voice that came **after** it (coefficient +0.246) more than the coda it had just heard (+0.121). The difference D = −0.124, date-bootstrap 95% interval [−0.303, +0.014]. It was negative whichever date was left out (6 of 6).
- The heard coda does carry information: adding it improves a leave-one-date-out forecast of the listener's duration on 5 of 6 dates. But the unheard coda carries more, so this is shared tempo, not a response to what was heard.
- How strong would following have to be to see it? Injecting synthetic following into the real targets, the frozen test first passes when the listener adopts **25%** of the heard deviation. Following weaker than about a quarter of the gap, or mutual following of equal strength, would be missed.

## Design

| Setting | Choice |
| --- | --- |
| Source | [S01](../../SOURCES.md#s01-dominica-dialogues) `sperm-whale-dialogues.csv`, revision 7228c8e, SHA-256 checked. Development dates only. |
| Unit | A target coda T of local role R inside one dialogue segment (`REC`), at least 3 clicks. |
| Own history | P, the last coda of R with the same click count, started at most 60 s before T. |
| Heard cue | H, the last coda of another role with the same click count, after P started, ending 0–10 s before T starts. |
| Unheard mirror | F, the first coda of H's role with the same click count, starting 0–10 s after T ends. |
| Model | `log(T) − log(P) = a + b_h (log H − log P) + b_f (log F − log P)`, ordinary least squares. D = b_h − b_f. |
| Decision | Following needs the 95% date interval of D above 0, D > 0 in at least 5 leave-one-date-out fits, and an out-of-sample gain on at least 5 dates. |

## Result

```text
Opportunities: 546 on 6 dates, 57 recordings
  per date: 2014-04-24 15, 2014-04-29 10, 2015-03-02 253, 2015-03-19 47, 2015-03-26 117, 2015-03-31 104
  click counts: 4:4, 5:542
Abstentions: no heard cue 1605; no own previous coda of this length 645; no unheard mirror 196; duplicate view on another tag 25; n<3 or zero duration 13
PRIMARY  b_heard +0.121  b_unheard +0.246  D -0.124  date-bootstrap 95% D [-0.303, +0.014]  b_heard [-0.073, +0.198]
Leave-one-date-out D: all six negative, from -0.218 (without 2015-03-02) to -0.082 (without 2015-03-26)
Out-of-sample: own plus heard beat own alone on 5/6 dates (worse on 2015-03-26)
Without the three most influential rows: D -0.222
Detection threshold: following of k = 0.25 passes; k = 0.20 fails (D +0.100 [-0.044, +0.216])
Sign check: injecting the impossible direction toward F drives D to -0.300 (k 0.2) and -0.475 (k 0.4)
VERDICT: NO DETECTABLE FOLLOWING. Upper 95% bound on D: +0.014
```

The 2014-04-16 date contributed nothing: its segments mix four- and five-click codas, so no target had a same-length own coda and a same-length cue. The plan said "5 of 7 dates"; with 6 scoring dates the threshold of 5 was kept. 2015-03-02 holds 253 of the 546 targets; leaving it out makes D more negative, not less.

## What this cannot exclude

- **The other whale may be the follower.** F comes after T, so a negative D is exactly what we would see if the *other* voice adjusted to the listener. This design cannot tell that apart from shared drift, and we do not claim it.
- **Mutual following** of equal strength in both directions is time-symmetric and looks like drift.
- **Weak following.** Below about a quarter of the heard deviation the test is blind (see the threshold).
- Role numbers are local to a tag; the recorder hearing a coda does not show that R heard it; travel time is ignored beyond requiring the cue to end before T starts. Almost all targets are five-click codas from one clan, so this says nothing about other coda types.
- [PR #12](https://github.com/DenisSergeevitch/whales2human/pull/12) ran a related time-mirror test on log duration across click counts and found a small, fragile positive gain; its same-click-count subset was flat. This page agrees with that subset and adds the direction (negative) and the detection threshold.

## Reproduce

```sh
D="$HOME/whales2human-inputs"
python3 -I experiments/rubato_bound.py "$D/S01/sperm-whale-dialogues.csv"
```

Standard library only, about 30 seconds. The output above is the expected output. A second implementation written separately with NumPy (same analyst, not shared code) reproduced 546 targets, the per-date counts and b_h +0.1215, b_f +0.2460, D −0.1245. No manual steps.

## Next decisive test

Use an encounter where both animals carry tags with synchronized clocks, so caller identity and travel time are known. Then score both directions separately: listener toward heard cue, and other voice toward the listener's coda. Asymmetry between the two would separate following from drift.

[Plan](../../experiments/rubato-bound-plan.md) · [Log](../../LOG.md) · [Sources](../../SOURCES.md)
