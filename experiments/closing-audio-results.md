# T03 · Can the closing-gap clicks of #348 be recovered in stereo?

**No link passed the frozen gate.** The positive control
(clip 1219 → [S01](../SOURCES.md#s01-dominica-dialogues) row 28) also
matched at +25 ms, so its decoy veto failed and **0 of 7** provisional
candidates could be accepted. A duration-blind prefix check did find
each candidate uniquely, but the full timing pattern also matched at
6–13 shifted positions, and the conditional stereo diagnostic left
**1 of 4** usable contrast pairs, below the three required. The
attribution question in
[#348](https://github.com/DenisSergeevitch/whales2human/pull/348)
stays open.

@aumkara · 2026-12-21 · exploratory retrieval and measurement check.
[Plan](closing-audio-plan.md) `e29bbb3` · [contrast plan](closing-audio-contrast.md)
`7ea66aa` · [code](closing_audio.py). We knew #348's reported counts,
the [#2](https://github.com/DenisSergeevitch/whales2human/pull/2)
placements, the [#162](https://github.com/DenisSergeevitch/whales2human/pull/162)
inventory and the [#133](../theories/failed/window-timing.md) crop
results before searching. No forecast of a recipient's behavior and no
new encounters; this checks what the public archive can supply.

## Reconstructing the population

Applying #348's own filters to the seven development dates of
[S19A](../SOURCES.md#s19a-retagged-deployment) — focal-first
deduplication (equal length, every gap within 2 ms on another same-day
tag), the W01 opening screen, and the first gap ≥100 ms from click nine
onward — reproduced their reported roster exactly: **33 focal events,
30 valid (29 from March 2), and 38 non-focal events, 17 valid**.

| Flow over 2,992 calls on the 13 development tags | Count |
| --- | ---: |
| Shorter than nine clicks | 2,784 |
| Longer than 41 clicks | 1 |
| Opening not eligible | 89 |
| Never reached a ≥100 ms gap from click nine | 46 |
| Duplicate view (S19A line 2556, `090b`) | 1 |
| **Kept events** | **71** |
| — focal: valid / outlier | 30 / 3 |
| — non-focal: valid / missing IPI / outlier / spread | 17 / 4 / 15 / 2 |

The one removed duplicate is a `sw090b` view (line 2556) of a train
already kept from `sw090a` (line 2261) on March 31. All 71 events sit
on six tags; March 2 (`sw061b`) carries 38 of them, as in #348.

## What the archive offered

No indexed clip from #2's 47 placements covers any roster event. Among
all 219 public stereo 120 kHz sizes, **16** match a whole event's
padded span within two frames, all on `sw061b001_124` (March 2):
roster lines 2, 3, 38, 39, 42, 45, 46, 48, 50, 51, 52, 119, 121, 123,
124 and 129, pointing to clips 1204, 1205, 1223, 1224, 1225, 1226,
1227, 1228, 1229, 1230, 1257, 1305, 1306, 1307, 1308 and 1335.

Following the frozen priority (valid focal by source line, then valid
non-focal, then invalid; one file per event; budget first), we fetched
**five new WAVs** — 1204, 1223, 1224, 1227, 1228 — for 4,979,904
bytes. With the seven previously held clips this uses 11,441,508 of the
12,000,000-byte cumulative cap; 558,492 bytes remain, too little for
any further excerpt. Nine length matches (lines 42, 50, 51, 52, 119,
121, 123, 124, 129) stayed untested for budget. Every fetched file
matched its [#162](lead-runs/clips.sha256) hash and RIFF header.

## The frozen gate and its failure

For each candidate the detector required, on both channels, the largest
absolute first difference within ±1 ms of every annotated click, at
least eight times the channel median, with peak residuals spanning ≤1 ms
— and failure at ±25 and ±50 ms and under time reversal.

Seven events passed the pattern at their length-implied position:
lines 2, 3, 38, 39, 45, 46 and 48 (all focal, valid; 129 marks, of which
16 follow the long gap). But the required positive control — 1219
mapping to S01 row 28, known from the earlier [#173](https://github.com/DenisSergeevitch/whales2human/issues/173)
search — **also passed at +25 ms** on both channels. Under the frozen
rule the control fails, so **none of the seven is accepted**. They
remain provisional links to one recording, `sw061b001_124`.

## How unique is the timing?

Scanning every integer millisecond from −450 to +450 ms (skipping
|shift| < 5 ms) with full-file thresholds, every candidate matched at
6–13 shifted positions — **66 shifted matches in total**, and the
control 1219 matched at 18. Shifts of +7, +10 and +16 ms passed in all
seven files. Adjacent shifts can reuse the same peaks, so this is a
stress count, not a chance probability; but a 1 ms peak window alone
clearly does not pin these placements.

Hiding duration changes the picture. Cutting every clip at exactly
1.300 s and testing the first nine clicks of every intact roster event
at +500 ms with prefix-recomputed thresholds, each of the seven files
matched **exactly one** event — its own — and the other five files
matched none: 7 hits in 840 tests (70 intact events × 12 files). The
links are unique under a duration-blind rule, which is necessary but
not sufficient: the detector still passes shifted full patterns, and
the seven events share one date.

## Can stereo separate another annotated voice?

Conditional on the seven provisional links, we projected every complete
other-role train of ≥4 clicks on the same tag into the assumed windows
with 5 ms margins. Four such trains exist (S19A lines 40, 44, 47 and 49,
all `Whale 2`, four clicks each). Only **one** (line 49 in clip 1228)
passed the original timing gates on both channels with clean marks;
lines 40 failed outright, and 44 and 47 also passed at +50 ms.

For each projected mark we measured interchannel balance (10·log10 of
the right/left energy ratio in a ±1 ms difference window) and relative
delay (frame offset of each channel's largest difference). Each group's
score is its median distance from the wearer's own regular-click center
(`|Δbalance|/3 dB + |Δdelay|/1 frame`):

| Clip | Wearer line | Other-role line | Timing gate | Placebo | Tail | Other role |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| 1224 | 39 | 40 | failed | 1.1916 | 4.5300 | 3.2215 |
| 1226 | 45 | 44 | +50 ms also passed | 0.0590 | 0.0709 | 4.8205 |
| 1227 | 46 | 47 | +50 ms also passed | 0.0217 | 0.0060 | 2.4941 |
| **1228** | **48** | **49** | **clean** | **0.5301** | **0.6641** | **3.8077** |

The diagnostic required the other role to score above the placebo in
**every** clean pair with **at least three** clean pairs. One clean pair
is below the floor, so **no attribution claim is possible**. In that
single pair the post-gap tail (0.6641) stayed close to the wearer's own
regular clicks and far from the other role's train (3.8077) —
consistent with the caller continuing, as #348's spacing analysis
assumed, but one pair cannot establish it. Under the stricter 40 ms
reverberation guard the four trains sit 9.2–16.3 ms from wearer marks,
so **zero** pairs qualify. In the three unclean pairs the other role
also scored far above the placebo; their projections are unreliable,
and in one of them (1224) the tail moved toward the other role's
signature — shown for transparency, not as evidence.

## What this leaves open

- The public S07 archive cannot support #348's attribution question
  under our frozen gate: its own positive control fails the decoy veto,
  and only one date is reachable at all.
- Interchannel balance and delay do separate the two annotated voices
  in these clips (other-role scores 2.49–4.82 against placebo
  0.02–1.19), so a recording with a verified placement could in
  principle test whose clicks follow the closing gap. It would need a
  mapping from excerpt to recording time, several dates, and more
  clean contrast pairs than this archive offers.
- Nine budget-excluded length matches and all non-`061b` events remain
  untested; with 558,492 bytes left, no further public excerpt fits the
  cap.

## Reproduce

Requires the two pinned CSVs (S01 `7228c8e`, S19A `aab40e2`, both
outside the checkout; see the plan), the
[release metadata](https://huggingface.co/datasets/orrp/DSWP/tree/a2e5d6dd02fc60343e1288c33314e14e8b7aa5be)
at `a2e5d6dd`, and the 12 WAVs in `$D/S07` (1204, 1205, 1219, 1223,
1224, 1226, 1227, 1228, 1266, 1278, 1302, 1413 — 11,441,508 bytes,
hashes in [#162](lead-runs/clips.sha256)). Python 3.11+, standard
library. From the repository root:

```sh
python3 -I experiments/closing_audio.py "$D"            # screen, no audio
python3 -I experiments/closing_audio.py "$D" --audio    # + frozen gate
python3 -I experiments/closing_audio.py "$D" --contrast # + diagnostics
```

Expected: 114 lines for the screen (71 events, 16 links), 154 with
`--audio` (32 link tests, 7 candidates, `control 0 unique 7 accepted
0`), 345 with `--contrast` (12 prefix lines totalling 7 hits, 8 shift
lines with 66+18 shifted matches, 145 mark lines, 18 scores, 4
contrast and pair lines). SHA-256 of the three outputs:
`1c4fbfcf…1afc2a76`, `84afb39d…36b01e9d`, `6570a540…6b18a798`.
No manual decisions after download. A separate NumPy recount
(`verify_closing_audio.py`, task-local) reproduced every event flag,
link, shift, mark, score and pair from the CSVs and raw PCM, including
the 71-event flow, the 16 length matches, all 840 prefix tests, all
7,136 shift-window checks, and the control failure at +25 ms.
