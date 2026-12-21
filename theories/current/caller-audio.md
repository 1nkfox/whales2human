# Who made each coda, read from the raw tag audio?

[NEW] · [#PR](https://github.com/DenisSergeevitch/whales2human/pull/PR) · @egbred · 2026-12-21 · reanalysis of reused recordings

**Inconclusive by the frozen rule, and the reason matters.** A
caller-attribution tool that reads only the waveform (click level,
pulse spacing measured from the audio, spectral centroid) separated
the tag wearer's codas from other whales' codas on three held-out
dates with balanced accuracy **0.95, 0.90 and 0.88**, against
**0.77, 0.68 and 0.72** for the table pulse-interval rule of
[T-71](voice-marker.md). It abstained on **31.1 %** of views on
2 March 2015, just over the 30 % limit written in advance, so the
verdict is inconclusive. Two findings outweigh the score:

- **The wearer labels are loudness labels.** The annotators' own
  intensity column predicts the focal flag with AUC 0.95–0.99 on the
  2018 tags, and level measured from the audio does the same on all
  four tags (0.94–0.99). A level-only rule nearly matched the full
  tool. Agreement with these labels therefore checks loudness, not
  identity. A loud companion would be credited to the wearer.
- **The table's pulse intervals hold for wearer codas and not for
  the others.** Audio IPI agreed with the [S19A](../../SOURCES.md#s19a-retagged-deployment)
  table within 0.10 ms for **91.9 %** of 86 wearer codas but only
  **64.8 %** of 71 other-whale codas, with errors of half or double the
  interval in both directions. The [S04](../../SOURCES.md#s04-may-recordings)
  worksheets gave 84.0 % and 53.1 %. Studies that compare non-focal
  IPIs between whales (T-71, T-176, T-158, T-386, T-403) rest on the
  weaker half.

[Plan](../../experiments/caller-audio-plan.md) ·
[Script](../../experiments/caller_audio.py) ·
[Replay](../../experiments/README.md#caller-from-tag-audio)

## Which public audio can be joined to labels

| Source | Audio | Labelled rows joinable | Two whales tagged at once |
| --- | --- | --- | --- |
| [S04](../../SOURCES.md#s04-may-recordings) Gubnitsky et al. | 30 mono 60 kHz tag clips, 2018 | 604 worksheet rows with a focal flag (sw140a, sw140b, sw143a); 243 more unflagged | Yes, sw140a/b on 20 May 2018, two overlapping windows |
| [S07](../../SOURCES.md#s07-wham-clips) DSWP/WhAM | 1,501 clips; 219 stereo 120 kHz (DTAG-3 format) | 177 sw061b rows of S19A (2 March 2015), joined by clip length and confirmed by clicks | No (one tag in the table that day) |
| S07, other formats | 1,282 clips at 44.1–96 kHz | Practically none: 228 length matches, all but 3 mono 44.1 kHz clips fail the click check | No |
| [S06](../../SOURCES.md#s06-depth-and-posture) vertical array | 30 five-channel WAVs, 13 April 2018, 5.15 GB | None (no tag or caller labels) | Array geometry |
| [S08](../../SOURCES.md#s08-hawaiian-array), [S09](../../SOURCES.md#s09-whalesonic), [S62R](../../SOURCES.md#s62r-remote-codas) | Towed, buoy, bottom and boat recordings | No per-caller labels | Array geometry (S08, S09) |

The DSWP stereo clips are the first public tag audio here with both
wearer and non-wearer labels and per-click table IPIs. Each clip holds
one coda with 0.5 s of margin, so clip length minus one second equals
the table's `Duration`. Of 219 stereo clips, 189 match exactly one
S19A row within two samples, all on sw061b. 177 also have a peak at
≥ 80 % of the predicted click times (12 fail). The same check with all
marks moved 30 ms later passes 24 of 189, so the click check alone is
weak; the IPI agreement below is the stronger confirmation.

## What was measured

Clicks were located as the largest 2–24 kHz envelope peak within
±2 ms of each annotated time; all 6,029 marked clicks fell inside
their files. Per click: peak level, IPI from the envelope
autocorrelation (1.5–5.5 ms, valid when the peak correlation ≥ 0.2;
4,540 clicks valid), spectral centroid 2–20 kHz, and on stereo clips
the lag between the two hydrophones. A synthetic three-pulse control
recovers IPIs of 2.0–4.5 ms within 0.03 ms at 60 and 120 kHz
(`--self-test`).

The wearer reference for each tag is label-free: the codas at or above
the tag's 75th level percentile. Features are level, IPI distance and
centroid relative to that reference. A ridge logistic rule was fitted
on two dates and scored on the third, abstaining when 0.2 < P < 0.8.

## Leave one date out

| Held-out date (views, wearer) | Tool, abstaining | Tool, forced | Table IPI (B1) | Audio IPI only (B2) | Level only (B3) |
| --- | --- | --- | --- | --- | --- |
| 2 Mar 2015, sw061b (177, 90) | **0.952** bal., 31.1 % abstain, ECE 0.122 | 0.888 | 0.770 | 0.790 | 0.883 |
| 20 May 2018, sw140a/b (432, 212) | **0.900**, 16.4 %, ECE 0.076 | 0.849 | 0.684 | 0.615 | 0.861 |
| 23 May 2018, sw143a (172, 117) | **0.883**, 6.4 %, ECE 0.075 | 0.873 | 0.716 | 0.626 | 0.864 |

Balanced accuracy on decided views. The majority rule (B0) scores 0.500
everywhere. B1 uses the labelled wearer codas for its signature, so it
is optimistic. Accuracy with Wilson 95 % intervals: 0.967 (0.919–0.987),
0.903 (0.868–0.929), 0.932 (0.882–0.961). Of the frozen conditions the
tool beat B0 on all dates, B1 on all three, kept ECE ≤ 0.10 on two,
and abstained ≤ 30 % on two. Weights put almost all the load on level
(standardized weight 3.3–3.7) and little on IPI distance (−0.3 to −1.2)
or centroid (|w| ≤ 0.17).

## Checks chosen after the score

None of these can change the verdict.

- **Single cues.** Focal-versus-other AUC for level 0.978, 0.991, 0.940,
  0.959 (sw061b, sw140a, sw140b, sw143a). IPI distance separates in the
  expected direction (1 − AUC 0.92, 0.88, 0.73, 0.75). The centroid
  flips direction between tags (0.30, 0.77, 0.44, 0.57) and is not a
  stable cue.
- **Circularity.** On S04 the worksheet `Intensity` alone predicts the
  focal flag with AUC 0.990, 0.946, 0.972, and our audio level tracks
  it (Spearman 0.95, 0.98, 0.88).
- **Two tags on 20 May 2018, label-free.** Rhythm matching links the
  same 22 codas across sw140a/sw140b as [T-202](../failed/sensor-shape.md).
  In all 11 single-credit links the louder tag is the credited wearer's.
  The louder tag resolves 7 of the 9 double credits to sw140a and 2 to
  sw140b, and both unflagged links to sw140b. Physics adds a test:
  a click reaches its own wearer's tag first. In window a15/b19 the
  louder-tag links and the earlier-arrival links coincide in **9 of 9**
  (offset ranks fully separated). In window a16/b21 they agree in only
  **6 of 13**, no better than chance, so level and timing disagree there
  and that window stays unresolved.
- **Stereo lag on sw061b.** The fixed rule (lag within 3 MAD of the loud
  reference) reached balanced accuracy 0.615. Wearer lags (median
  −0.03 µs, IQR −6.8 to +2.1) overlap other whales' lags (−1.6 µs, IQR
  −15.4 to +5.0). As measured here the two DTAG hydrophones do not
  separate callers.
- **Table disagreements.** Every audio/table difference above 0.25 ms
  is listed by the script (19 on sw061b, 115 on S04). Most are
  non-focal codas where one method reads half or double the other's
  interval. Five S19A non-focal values lie below 1.75 ms, which would
  imply a very small animal; for four of them the audio reads
  2.6–3.2 ms. Which reading is right needs a human check of the
  waveform, not this script.

## What this means for other tracks

- Treat role 1 on these tags as "loudest on this tag". That usually is
  the wearer, but a close companion can take its place, and nothing in
  the labels can show when.
- Do not use table IPIs of non-focal codas as a voice without checking
  them; a third of them disagree with the waveform by more than 0.1 ms.
- The 17 PINCHY credits questioned on 31 March 2015
  ([T-297](pair-range.md)) cannot be checked from public audio: no
  public clip from sw090a/b passes the join.

## What this cannot show

All scores reuse recordings that other studies have analysed, and the
labels come from annotators who probably used loudness. Three dates in
two years from two recording systems are a thin basis for transfer.
The tool says wearer or not; it does not name the other whale, and it
says nothing about who heard a call.

## Next test

Phase 2 needs a label that does not come from loudness: arrival order
on synchronized tags or array positions. Concretely: (1) repeat the
cross-tag timing test with clock drift modelled on longer S04
windows and on the 2015 pairs if raw tag audio becomes available;
(2) localize sources on the S06 vertical array and test whether the
audio IPI clusters follow positions; (3) refit with the stereo cue
measured on the direct path only.
