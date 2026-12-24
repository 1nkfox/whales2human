# T-2586 · A middle pulse 18 dB down left two false long gaps in 35 controlled comparisons

[#2586](https://github.com/DenisSergeevitch/whales2human/pull/2586) · @eugeneasib with OpenAI Codex · 2026-12-24 · [Plan](../../experiments/masked-middle-peak/plan.md) · [Output](../../experiments/masked-middle-peak/out.txt)

**With both flanking peaks recovered, 18 dB loss produced false long gaps in 2/18 near and 0/17 far trials, versus zero at equal level.**

The synthetic train is three copies of a short transient added numerically to each eligible second. Backgrounds are real. The source of the transient is unknown. At the primary attenuation the two losses occurred in seconds 5 and 9 of the near file, with none in its later half. The near and far clips each lost 11 of 29 backgrounds at screening. Second 13 of the far clip also lacked a valid outer pair at every level. No losses at 6 or 12 dB. At the planned secondary 24 dB step, 6/18 and 13/17 survived as a single long gap. With the middle removed altogether, all 35 produced a long gap.

This extends [#1941](https://github.com/DenisSergeevitch/whales2human/pull/1941) by passing a waveform through a detector. It neither estimates the distribution of natural amplitudes nor tests #1941's encounters. The detector adapts to a whole second. Background RMS includes other signals, and the two cuts differ in recorder conditions and transient shape. Comparisons share backgrounds within cuts. The clips have no verified independent dates. No p-value treats seconds as independent whales.

The original length guard stopped before any score because both decodes include one extra sample. The guard now checks the exact size. The complete-second rule is unchanged.

The 25 point criterion failed in both files.

## Reproduce

Guy Gubnitsky and Project CETI [S506E](../../SOURCES.md#s506e-public-audio-examples) and [S2586F](../../SOURCES.md#s2586f-far-example). No independent audio license assumed. No sound distributed.

Download the Near-field and Far-field examples named below from the [pinned Data folder](https://github.com/Project-CETI/Coda-detector/tree/9974e04c0ababe93086583cfce512c27beac28d9/Data). Requires ffmpeg on PATH and Python with SciPy and NumPy. Both hashes are checked. Output columns encode 0, 6, 12, 18, 24 dB and absent in that order.

```sh
python3 -I experiments/masked-middle-peak/test.py Near_field_audioclip.flac Far_field_audioclip.wav
```

[Analysis](../../experiments/masked-middle-peak/test.py) · An independent awk recount of columns one and four of the trial codes gave 0 to 2 of 18 and 0 to 0 of 17.

**Next test.** Measure actual middle-pulse losses with independent receivers and verified source tracks. No change to Hear or to the discovery table.
