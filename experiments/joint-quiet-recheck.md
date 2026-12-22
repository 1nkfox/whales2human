# Recheck: joint settling against a pre-level-matched null

@aklto with Claude Code · recheck of [T02 · Joint settling](../theories/current/joint-quiet.md)
([#1112](https://github.com/DenisSergeevitch/whales2human/pull/1112)) ·
[Plan](joint-quiet-recheck-plan.md) (committed before scoring) ·
[Code](joint_quiet_recheck.py)

**Exploratory. Same four dates as #1112.** This is a third-party
sensitivity check of one rival explanation, written with separate
code. It is not an independent replication.

## Result in one paragraph

The joint settling rate is not explained by regression to the mean
from a busy pre-window. Against shifts of both tags that match each
tag's pre-window level within a factor 1.25, the cue rate stayed above
the control rate on all three dates that kept cues. Without the single
2015-04-01 cue the gain is **24.3 points** (36.7% vs 12.4%). But the same
single-tag rule after **other** external codas on the same eight tags
shows no effect beyond matched controls (+4.9 points, p = 0.11–0.12).
So the effect is tied to the 51 codas logged on both tags, not to
external codas in general. Three of the 17 merged hits (rows
2196, 2200, 2207) do look like regression cases: their second-tag pre
levels (1.05, 0.73, 0.85) are among the highest on the date and matched controls pass 60–70% of the time
(post hoc, factor 1.5).

## Reproduction

`recount_quiet.py` (merged) printed 111 / 92 / 51 and equal-date gain
0.3125. My separately written selector rebuilt the same 111 / 92 / 51
and the same 17 joint hits by row number.

## Test 1 (primary, planned): joint rule vs pre-matched joint shifts

Shifts of 10–300 s, same δ on both tags, each tag's control pre value
within ×1.25 of its cue pre value, ≥5 matched shifts per cue.

| Date | Cues scored | Cue rate | Matched control | Unmatched control |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-29 119a/b | 5 of 8 | 0.400 | 0.086 | 0.129 |
| 2015-03-19 078b/c | 0 of 2 | – | – | – |
| 2015-03-31 090a/b | 30 of 40 | 0.333 | 0.162 | 0.139 |
| 2015-04-01 091a/b | 1 of 1 | 1.000 | 0.000 | 0.136 |

- Abstained: 15 of 51 cues had fewer than 5 matched shifts (both
  078b/c cues; 4 of the 17 merged hits: 3556, 2196, 2200, 2207).
- Equal-date: 57.8% vs 8.3%, gain **49.5 points**. Monte Carlo (10,000
  draws, one matched shift per cue): 95% range 2.2–17.8%, p < 0.0001.
- Without 2015-04-01: 36.7% vs 12.4%, gain **24.3 points**. Post hoc
  draws for that subset: 95% range 3.3–26.7%, p = 0.0003.
- Omitting one date: +58.6 (no 119), +65.7 (no 090), +24.3 (no 091).
- Pre percentile of each cue among the same tag's shifted pre values:
  median 0.43 on the first tag and 0.73 on the second; above 0.5 in
  22/51 and 31/51. The pre window is elevated on one tag of each pair,
  not on both.
- Planned verdict: **survives** (gain ≥ 10 points, p ≤ 0.05, ≥ 10 points
  without April 1).

### Post hoc sensitivity: matching factor 1.5

Run after seeing the primary output because 15 cues abstained. 4 of 51
abstain. Equal-date 57.2% vs 14.6%, gain 42.7 points, p = 0.0008;
without April 1 gain 18.75 points. The three high-pre hits 2196, 2200
and 2207 enter with matched-control rates of 0.60, 0.67 and 0.70.

## Test 2 (secondary, planned): single-tag rule on other external codas

475 unmatched external codas (Whale > 1, Focal = 0, 5–40 clicks) on
the eight tags, 245 taken at ≥ 8 s spacing per tag, 0 invalid windows,
3 abstained, 242 scored.

| Date | n | Cue rate | Matched control | Unmatched ±12 s |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-29 | 21 | 0.429 | 0.385 | 0.476 |
| 2015-03-19 | 17 | 0.294 | 0.296 | 0.471 |
| 2015-03-31 | 136 | 0.434 | 0.373 | 0.357 |
| 2015-04-01 | 68 | 0.397 | 0.305 | 0.279 |

Equal-date 38.8% vs 34.0%, gain 4.9 points; p = 0.1196 in the first run
and 0.1135 after the post hoc lines changed the random stream. Against
unmatched ±12 s shifts, −0.7 points. Planned verdict: **no single-tag
settling beyond matched shifts.** By contrast, at the 51 joint cues each
tag alone passed about 60% of the time (the merged re-paired rate
35.6% is the product of the two).

## Units and what this cannot exclude

- Unit is the cue; 30 of 36 scored cues come from one bout on
  2015-03-31 (CSV rows 2043–2285). Their control shift
  pools overlap. The Monte Carlo resamples controls with cues held
  fixed, so it treats cues as independent and understates uncertainty.
  Only three dates contribute, one with a single cue.
- Pre-level matching does not match pitch trend, stroke phase, dive
  phase or the wearer's own clicking.
- Why codas heard on both tags differ from codas heard on one is open.
  Reception on both tags may select moments of particular posture or
  low flow noise, which could also shape the next 4 s of pitch.
- Abstention removed the cues with the most extreme pre levels under
  the planned factor; the post hoc 1.5 run shows the verdict does not
  depend on that.

## Commands

From the repository root, with inputs verified by SHA-256 in the script
(S19A retagged CSV `17b37605…`, S06 v2 prh10 for 119a/b, 078b/c,
090a/b, 091a/b):

```sh
python3 -I experiments/joint_quiet_recheck.py "$D/retagged.csv" "$D/S06"
python3 -I experiments/joint_quiet_recheck.py "$D/retagged.csv" "$D/S06" 1.5
```

The first prints the Test 1 and Test 2 numbers above; the second is the
post hoc factor-1.5 sensitivity. Random seed 20261222. Python 3,
numpy, scipy. No manual decisions.
