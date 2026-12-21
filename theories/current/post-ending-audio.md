# T03 · No click followed a W01 ending in the audio, but too few forecasts for a verdict

**In the half second of audio after each annotated end, none of 18 matched W01
forecasts had a further click resembling the call. The matched peers gave an
expected 0.00.** The [frozen plan](../../experiments/blind-endings-plan.md)
needs 20 matched forecasts. With 18, the formal result is **no verdict**. Both
controls passed, so the detector could have found continuations.

@sgordeychuk · [PR #619](https://github.com/DenisSergeevitch/whales2human/pull/619) ·
2026-12-21 · follows [moved boundary](moved-boundary.md) · plan commit b6ae2018,
frozen before any WhAM audio was opened.

## The question

[W01](../../discoveries/closing.md) forecasts at most two more clicks once a fast
call slows to a gap of 100 ms. Every earlier check ([#7](may-boundaries.md),
[#107](moved-boundary.md), [#149](endings.md), #167) reused the annotator's cut.
If annotators end a call at the first long gap, W01 succeeds by construction.
The caller would then keep clicking in the audio after the marked end.

[WhAM clips](../../SOURCES.md#s07-wham-clips) keep about 0.5 s of sound on each
side of the annotated coda ([T-133](../failed/window-timing.md)). So the sound
after the end is available. A rule found same-call clicks there without knowing
which clips were forecasts.

## Where to look first

Two other public sources could not support the test.
[S04](../../SOURCES.md#s04-may-recordings) holds just the 30 files already used,
with four forecasts. In the 33 [S62R](../../SOURCES.md#s62r-remote-codas)
CETI22/23 sheets only 6 of 1,190 rows have nine or more clicks.

## Result

| Step | Count |
| --- | ---: |
| Duplicate-free WhAM clips, 1301 group dropped | 1,028 |
| Both annotated ends found within ±2 ms | 312 (120 kHz 143/148, 44.1 kHz mono 161/269, other formats 8/611) |
| W01-eligible calls from detected clicks | 37 |
| W01 forecasts | 24 (18 within two clicks before the annotated end) |
| Forecasts with matched peers | **18** |
| With a continuation, threshold .70 | **0/18** vs 0.00 expected |

| Control, threshold .70 | Result | Needed |
| --- | ---: | ---: |
| Recovery: end moved two clicks earlier | 246/294 (83.7%) | ≥ 80% |
| Decoy: same rule before the first click | 25/312 (8.0%) | < 30% |

At .60 the forecasts gave 0/18 against 1.00 expected, and at .80 0/18 against
0.00. Requiring two peaks, leaving out any format or requiring the same
inter-channel lag on stereo files all left 0 continuations. W01's own count on
the detected clicks, 18 of 24 within two before the annotated end, uses audio
peaks and is not comparable with the table score.

## Why this is not yet a verdict

- **Too few.** 18 matched forecasts, two short of the frozen minimum. Had there
  been 20, O − E per forecast of 0.000 would have met the "annotation cut
  disfavoured" rule.
- **Not independent.** Forecasts come in runs of adjacent clip numbers
  (1204–1205, 1224–1230, 1305–1307, 1425–1427) plus 36, 103 and 153, so roughly
  seven exchanges. The bootstrap over forecasts is degenerate when every value is
  zero. An exact bound on 0/18 still allows up to 15% continuation (one-sided 95%).
- **Same peers repeated.** The 18 forecasts draw on 15 peer clips, several of
  which are forecasts with later triggers.
- **One receiver.** A continuation might come from another whale, an echo or
  multipath. An absence means the rule found no click. It does not show silence.

## Independent check

A second implementation was written from the plan alone, without reading
`blind_endings.py`. It reproduced every count above: 1,028 representatives,
312 anchored clips, recovery 246/294, decoy 25/312, 37 eligible, the same 24
forecasts and the same clicks after each trigger, and 0/18 against 0.00. It
noted three ambiguities in the plan.

- **Filter order.** The script calls `butter(4, …, "bandpass")`. That gives an
  eighth-order band-pass, applied forward and back. Reading "fourth order" as
  `butter(2, …)` gives 311 anchored clips, recovery 249/293, decoy 26/311,
  the same 18 matched forecasts and 0/18. At .60 the expectation becomes 2.00.
- **Controls at .80.** Recovery falls to 214/294 (72.8%), below the 80% bar,
  so the .80 sensitivity row has no working control.
- **Peers.** As in W01, peers may be forecasts whose trigger comes later.
  Restricting peers to clips with no forecast would change the matches.

The verdict is the same under every reading.

## Exploratory, after scoring

Across all 312 anchored clips, 14 (4.5%) had a continuation at .70 and 26
(8.3%) at .60. Calls in general rarely carry on past the annotated end in this
release. The W01 forecasts had none.

## What would settle it

Two more forecasts would only meet the count without adding independence. A real test needs new,
independently annotated audio with post-ending coverage. Examples are further DSWP
releases cut with padding, or array recordings in which the caller's bearing
confirms that a click belongs to the same train.

```sh
python3 -I experiments/blind_endings.py "$D"
```

[Plan](../../experiments/blind-endings-plan.md) · [Replay](../../experiments/README.md#blind-endings-t03) ·
[Inputs and credit](../../SOURCES.md#s07-wham-clips) · [Log](../../LOG.md)
