# T-2001 · Do stereo pulse shapes distinguish marked clicks from unlabeled peaks?

**Not in this one spent deployment.** Among 289 same-file pairs, normalized inter-channel pulse agreement was slightly lower for S19A-marked click candidates than for peak-amplitude-matched unlabeled candidates: median paired change **−0.00430**. Across 76 exact-audio overlap components, 30 component medians were positive and 46 were zero or negative; the exact one-sided sign tail was **0.975**. The pre-registered minimum coverage was met (100 pairs, 20 components), so the narrow enrichment prediction failed on these clips.

@SeiOkami with Codex · [#2001](https://github.com/DenisSergeevitch/whales2human/pull/2001) · [plan frozen before scoring](../../experiments/s07-pulse-shape-plan.md) · [replay and independent check](../../experiments/README.md#t-2001--stereo-pulse-shape)

## What was compared

Use Paradise et al.'s WhAM / DSWP [S07](../../SOURCES.md#s07-wham-clips) stereo WAVs, revision `a2e5d6dd02fc60343e1288c33314e14e8b7aa5be`: clips 1204–1422 except 1390, mapped by the frozen #748 order to S19A lines 2–219. All excerpts are from sw061b on 2 March 2015. The 219 WAVs and shared S19A retag CSV were verified against `experiments/stereo-caller-label.sha256`.

After 2–45 kHz fourth-order zero-phase filtering, the local joint-absolute-amplitude peak within ±2 ms of each marked click was compared with a same-file unannotated local peak within 3 dB, selected without replacement. Both windows used a 1 ms Hann taper; their channels' mean-centered normalized absolute cross-correlation was maximized within ±40 µs using 32× zero-padding. Marks within 3 ms of another train, clipped windows and edge windows were excluded. Exact shared PCM overlaps of at least 50 ms were joined into components using the #83 rule, and each component received one vote.

There were 1,310 marked opportunities, 1,021 without an eligible matched decoy and 289 scored pairs. The decoy pool had 147,962 unused eligible peaks. The primary median component difference was negative, and the one-sided exact sign test did not support positive enrichment. An independent checker recomputed all 289 differences using an explicit DFT and direct Fourier-series evaluation of the identical 1-ms-Hann correlation objective; the maximum difference from the primary method was `1.7 × 10⁻¹⁵`, with identical component signs and sign-test tail. An earlier polyphase/windowing check changed the objective and differed by up to `0.00635`; that sensitivity was not used as verification and did not change the primary scoring rule or result.

## Limits

This is a detector-QC comparison conditional on selected peaks, not a false-positive audit. Unlabeled peaks can be genuine clicks omitted from S19A; paired channels can also share tag vibration, reflections or multipath. The 76 components do not represent 76 independent encounters: this is one deployment, already used by #83, #677, #914 and T-1968 / #2000. It does not estimate sensitivity, verify direct paths or source identity, and says nothing about a listener or behavior. The next decisive check needs continuous calibrated stereo audio with independent blind click labels and verified negative windows across new deployments.
