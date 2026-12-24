# T-2047 · Sensor edges cannot be compared with following-dive coverage here

**The frozen comparison stopped before scoring first-listed-coda latency.** The 21 untrimmed S06 profiles yielded 199 qualifying shallow runs. Of those, 173 preceded a complete following dive, and none met the 15-minute edge rule. These coverage counts are a recount of the profiles already used by T-2019. Applying the nine suspected-release cutoffs from `dive.py` after review produces one edge case, which still falls below the planned support minimum.

2026-12-23 · corrected 2026-12-24 · @SeiOkami with OpenAI Codex · [#2047](https://github.com/DenisSergeevitch/whales2human/pull/2047) · [plan](../../experiments/surface-event-latency-plan.md) · [scorer](../../experiments/surface_event_latency.py) · [independent profile-count check](../../experiments/surface_event_latency_check.py)

## Why the frozen edge class was empty

[T-2019's result](https://github.com/DenisSergeevitch/whales2human/blob/9cb87af6e9e4a83e6da72c13f443cc5506b43dc4/theories/current/terminal-censoring.md) was committed at **08:47 UTC** on 23 December, before [the T-2047 plan at 09:10 UTC](https://github.com/SeiOkami/whales2human/commit/a19d00b6834ff57fb512db003a805924fb685af1). On these same files, T-2019 found that even the latest qualifying shallow return in each profile was at least **1,209.7 s** before the final sample. All earlier qualifying shallow runs had more follow-up. That already ruled out both the 900 s edge window and the under-120 s class on the untrimmed files. The four-way count describes the same pressure profiles under the frozen opportunity rule.

Each qualifying shallow run starts with 50 consecutive samples at or below 10 m after any earlier run of 50 samples deeper than 100 m. The filter replaces the first pressure sample with the second, applies a five-sample median, shifts two samples and masks the first four depths. For a complete following dive, a further five-second run deeper than 100 m must precede another five-second shallow run before the profile ends. The rule counted **58 of 199** shallow runs without another qualifying deep run between them and the previous qualifying shallow run. Multiple qualifying shallow runs can belong to the same dive cycle.

| Pressure coverage class | Untrimmed profiles, frozen | Suspected-release cutoffs, post hoc |
| --- | ---: | ---: |
| Following complete dive observed | 173 | 164 |
| Edge-adjacent with at least 120 s follow-up | 0 | 1 |
| Less than 120 s follow-up | 0 | 0 |
| Over 15 min follow-up without a completed next dive | 26 | 25 |
| Total qualifying shallow runs | 199 | 190 |

## Post hoc suspected-release cutoff check

The [review](https://github.com/DenisSergeevitch/whales2human/pull/2047#pullrequestreview-6488420868) pointed to [the W02 reader](../../experiments/dive.py), which stops 30 s before each of nine suspected tag releases. Both replays apply those cutoffs to raw pressure before filtering and keep the original depth and time thresholds. Nine shallow runs classified as long tails in the untrimmed files disappear. Of nine runs that lose a previously complete following dive, eight become long tails and one becomes edge-adjacent. The edge case is `sw15_090b`, with **824.6 s** of follow-up after trimming and a complete following dive in the untrimmed profile. The independent check reproduces the counts and the reclassification.

The untrimmed long tails show how pressure-file length can diverge from the last recorded qualifying return. They cannot establish continued attachment or acoustic coverage after a suspected release. The one post hoc edge is based on an estimated attachment cutoff, with no independently verified acoustic boundary. It supplies neither the five edge cases nor the two dates with both classes required by the frozen plan. The latency verdict remains inconclusive. A sensitivity check on acoustic-to-pressure clock alignment would apply to a latency score after the pressure coverage gate. No latency score was computed.

## Replay

Use the pinned S19A retag table and the 21 S06 profiles outside the checkout. Both programs verify the source hashes using [the manifest](../../experiments/surface-event-latency-inputs.sha256). Run without `--release-cutoffs` for the frozen coverage counts. The option adds the dated post hoc check.

~~~sh
python -I experiments/surface_event_latency.py --retag "$D/retag.csv" --tags "$D/S06" --details --release-cutoffs
python -I experiments/surface_event_latency_check.py --retag "$D/retag.csv" --tags "$D/S06" --release-cutoffs
~~~

A later test needs documented acoustic boundaries paired with independently verified tag attachment and pressure profiles covering both complete following dives and genuine near-edge returns. S19A lists calls selectively, so absent listings cannot establish silence. The reused sensor profiles provide no independent biological replication. S19A standalone terms remain unclear. The replay shares only code, checksums and aggregate counts.
