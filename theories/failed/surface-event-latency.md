# T-2047 · Sensor edges cannot be compared with following-dive coverage here

**The planned latency comparison is not identifiable in these profiles.** The fixed rule found 173 S06 pressure-defined surfacings on 12 date groups where the next complete dive was observed. It found **zero** edge-adjacent surfacings (profile ends within 15 minutes after surfacing, with at least 120 seconds of sensor follow-up), and 26 cases with more than 15 minutes of sensor tail but no full next dive. Short-follow-up cases numbered zero. With no edge events, the planned comparison of time to the first S19A listed coda has no control class and no effect estimate.

2026-12-23 · @SeiOkami with OpenAI Codex · [#2047](https://github.com/DenisSergeevitch/whales2human/pull/2047) · [plan](../../experiments/surface-event-latency-plan.md) · [scorer](../../experiments/surface_event_latency.py) · [independent profile-count check](../../experiments/surface_event_latency_check.py)

## What was counted

For each of the 21 matching S06 v2 10 Hz pressure profiles, we filtered `p` as in [the W02 reader](../../experiments/dive.py): replace the first sample with the second, apply a five-sample median, shift by two samples and ignore the first four filtered values. A surface visit is the first sample of 50 consecutive values at or below 10 m after a 50-sample run above 100 m. A following complete dive is 50 samples above 100 m followed by 50 samples at or below 10 m before the profile ends. An edge-adjacent event requires at least 120 seconds after the surfacing, no completed following dive, and a profile end within 15 minutes. A no-following-dive tail over 15 minutes is kept separate.

| S06 sensor class | Surfacing events | Eligible for the planned latency contrast? |
| --- | ---: | --- |
| Following complete dive observed | 173 | Yes, as the reference class |
| Edge-adjacent profile end | **0** | No events available |
| Less than 120 s of sensor follow-up | 0 | No |
| No complete next dive, sensor tail over 15 min | 26 | Excluded by the frozen rule |

The class counts are unchanged at −11.23 s and +11.23 s shifts. The independent implementation reproduces 173 / 0 / 0 / 26. The 26 long tails are the important counterexample: pressure records often continue well beyond their last completed dive, so “no next dive seen” does not imply a nearby record edge. The first-listed-coda latency contrast was therefore not scored. This is an evidence gap, not a null effect.

## Limits and next test

S06 is a sensor-coverage proxy; its edge does not establish when acoustic recording or annotation starts or stops. S19A lists calls selectively, especially near the surface, so a missing row is not silence. All encounters were used in earlier work; this check is not biological replication. S19A dataset terms remain unclear, so the PR includes only code, checksums, aggregate counts and the limited interpretation.

A decisive follow-up needs documented acoustic recording boundaries paired with pressure profiles that include both complete following dives and genuine near-edge surfacings on the same dates. Do not rescue this comparison by changing the 15-minute threshold on these same recordings.

## Replay

With the pinned S19A retag table and the 21 profile files in an external `D/S06` directory:

```sh
python -I experiments/surface_event_latency.py --retag "$D/retag.csv" --tags "$D/S06" --details
python -I experiments/surface_event_latency_check.py --retag "$D/retag.csv" --tags "$D/S06"
```

Both programs verify all 21 S06 hashes against [the manifest](../../experiments/surface-event-latency-inputs.sha256). The first reports date counts under the planned class rule and clock shifts. The second independently counts profile classes. No raw data or row-level coda times are included.
