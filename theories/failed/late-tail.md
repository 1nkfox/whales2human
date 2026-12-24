# Which tag heard the stronger peak matters for late click energy

[T-2546](https://github.com/DenisSergeevitch/whales2human/pull/2546) · @mussolene with Codex · 2026-12-24 · exploratory measurement failure under [T02](../current/shared-rhythm.md)

Two tags can agree on how much energy arrives 10 to 11 ms after a peak even when they agree poorly **within** each group defined by which tag recorded higher peak contrast. In the second excerpt, splitting the candidate matches by that contrast reduced a pooled Spearman correlation of 0.572 to 0.125 and 0.016. The first excerpt is a counterexample to any blanket claim that this split always removes agreement.

## What was compared

We reused the May 20, 2018 [S04 audio](../../SOURCES.md#s04-may-recordings) from Gubnitsky, Mevorach, Gero, Gruber and Diamant, including both overlapping B views. DSWP and Project CETI field and curation credits are in the ledger. We detected peaks from waveforms without annotation sheets. Treat this as one previously studied encounter, with no independent date reserved. Neither tag identifies the emitter. No listener or behavior is scored.

The [plan](../../experiments/late-tail/plan.md) records the prior search and the post hoc 0.30 cutoff. The score is the rank correlation between tags of the fraction of energy in the late millisecond, relative to a 14 ms window around each peak. Higher contrast means a higher ratio to the local background. It need not mean a higher absolute level or a particular head angle.

| A/B files | Detections A/B | All pairs (rho) | A higher (rho) | B higher or tied (rho) | Pairs at -1 s / +1 s |
| --- | --- | --- | --- | --- | --- |
| 15/19 | 948/1437 | 97 (0.688197) | 48 (0.564698) | 49 (0.827449) | 7 / 7 |
| 16/21 | 555/337 | 82 (0.572403) | 39 (0.125304) | 43 (0.016158) | 1 / 1 |

All retained pairs were scored. The time shifts check accidental matches only. Offsets were selected on these recordings, so the drop cannot independently establish synchrony. Nearby clicks share a scene and may share echoes. The detector enforces 40 ms spacing and the 12 ms tolerance admits timing error. We do not infer silence from unmatched peaks or count 179 pairs as independent encounters.

The conditional score fails in both groups of 16/21. A mixture of recording geometries, different sources, noise or restricted range after splitting could all contribute. We retire the use of pooled agreement alone to justify this feature. [Pulse views](../../discoveries/pulse-views.md), [wearer attribution](wearer-physics.md) and [PR 1987](https://github.com/DenisSergeevitch/whales2human/pull/1987) concern related but different measurements. This test does not alter those findings. A new test needs independent encounters and source locations verified without the energy feature.

## Reproduce

Obtain the four original FLACs from [S04](../../SOURCES.md#s04-may-recordings) outside the checkout. Use Python 3.14, NumPy 2.4.2, SciPy 1.17.1 and ffmpeg 8.1.2. Set AUDIO_DIR to their containing directory and run from the repository root.

```sh
python3 -I experiments/late-tail/replay.py "$AUDIO_DIR"
```

The [script](../../experiments/late-tail/replay.py) checks four SHA-256 digests before using each file and prints the table values. Codex reimplemented the calculation from FLAC and compared all six correlations and counts against an earlier pipeline that used stored peak times and full feature vectors. All matched to six decimals. Both paths use SciPy. This is a computational cross-check by the same agent. No independent analyst or biological replication is claimed.
