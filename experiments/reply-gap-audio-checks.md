# Gate and alignment before scoring

Committed before any unmarked candidate was counted. Command: `reply_gap_audio.py "$D" --gate`. [Plan](reply-gap-audio-plan.md). The plan named a new manifest, `reply-gap-audio.sha256`; the 19 FLAC files turned out byte-identical to the existing [may-audio.sha256](may-audio.sha256) from [#7](https://github.com/DenisSergeevitch/whales2human/pull/7), so the scripts check that manifest and read the FLACs from `$D/S04` beside the worksheets.

All 19 recordings align without an offset: annotated wearer clicks sit on loud transients (median peak 5,658–32,198 times the random-time level). The threshold is 0.5 × the 10th percentile of annotated wearer click peaks in each recording (each has at least 20 wearer clicks).

| Recording | Threshold | Wearer clicks above | Non-wearer clicks above |
| --- | ---: | ---: | ---: |
| sw140a_Coda_2 | 0.516 | 0.980 (50) | 0.080 (100) |
| sw140a_Coda_3 | 0.516 | 1.000 (25) | 0.273 (55) |
| sw140a_Coda_15 | 0.499 | 0.974 (38) | 0.179 (56) |
| sw140a_Coda_16 | 0.452 | 1.000 (71) | 0.103 (39) |
| sw140b_Coda_11 | 0.334 | 0.958 (120) | 0.583 (96) |
| sw140b_Coda_12 | 0.437 | 1.000 (64) | 0.000 (49) |
| sw140b_Coda_13 | 0.290 | 1.000 (66) | 0.673 (52) |
| sw140b_Coda_14 | 0.431 | 1.000 (40) | none |
| sw140b_Coda_25 | 0.325 | 0.991 (117) | 0.337 (273) |
| sw140b_Coda_27 | 0.208 | 0.974 (153) | 0.228 (290) |
| sw143a_Coda_1 | 0.418 | 1.000 (40) | none |
| sw143a_Coda_2 | 0.494 | 1.000 (68) | 0.000 (10) |
| sw143a_Coda_3 | 0.460 | 1.000 (109) | 0.414 (29) |
| sw143a_Coda_4 | 0.502 | 1.000 (48) | 1.000 (10) |
| sw143a_Coda_5 | 0.503 | 0.980 (50) | 0.000 (24) |
| sw143a_Coda_6 | 0.376 | 1.000 (40) | none |
| sw143a_Coda_7 | 0.494 | 1.000 (137) | 0.101 (168) |
| sw143a_Coda_8 | 0.504 | 0.990 (99) | 0.600 (55) |
| sw143a_Coda_9 | 0.280 | 1.000 (28) | none |

Click counts in brackets. **Recall** of voice-checked wearer codas: **230/239 = 0.962** overall and **53/54 = 0.981** for wearer codas that follow a non-wearer coda ending 0–4 s earlier. **Gate: pass.**

**Caveat recorded before scoring.** Loudness does not separate the wearer from every other voice. In sw140b_Coda_11, sw140b_Coda_13, sw143a_Coda_4 and sw143a_Coda_8 more than half the annotated non-wearer clicks reach the threshold. An unmarked loud candidate in those recordings may be another whale. The plan is unchanged; this limits how a large unmarked count could be read, not a small one.
