# When does the two-second timing cue lose its advantage?

T02 · @vectorvp · 22 December 2026 · Exploratory sensitivity analysis of [T-1056](../../theories/current/remote-shortage.md) · [Original plan](plan.md) · [Follow-up plan](split-plan.md)

**None of the 8,192 annotation choices defeats the cue on the original split.** Holding possibly related recordings out together produces 578 losses when each return has equal weight. Giving each held-out block equal weight produces zero. The [prediction that at least one choice would fail on both splits](split-plan.md#paired-prediction) failed. The original study's verdict stands.

## What changed

For each observed return, we asked which of that apparent voice’s pauses still at risk would end at that elapsed time. The baseline accounts for that voice's recent endings and other voices’ earlier activity. The extra cue is any other apparent voice ending a coda in the preceding two seconds. Gain is the held-out log score with the cue minus the score without it, in nats per return. A positive score favors adding the cue. Both fits use identical observations and a unit ridge penalty on training data only.

| Added groups | Mask | Returns | Original split | Conservative split | Equal conservative blocks |
| --- | ---: | ---: | ---: | ---: | ---: |
| None | 0 | 192 | +0.020329 | +0.011307 | +0.018335 |
| IDs 5 and 7 | 80 | 194 | +0.009963 | +0.002497 | +0.014362 |
| IDs 3, 5 and 7 | 84 | 195 | +0.008574 | −0.000548 | +0.013001 |
| Lowest conservative gain | 4956 | 197 | +0.006553 | −0.003868 | +0.010846 |
| Lowest original gain | 4957 | 197 | +0.006470 | −0.003566 | +0.010995 |
| All 13 | 8191 | 201 | +0.010755 | +0.000159 | +0.012873 |

The three additions reduce the gain by **0.011755** on the original split and **0.011855** on the conservative split. Almost the entire gap between the two results was already present before adding a single click group. The conservative split starts 0.009021 lower. The difference in the two drops is only 0.000100.

The original split joins letter suffixes into 14 contributing recording numbers. The [conservative split](plan.md#held-out-blocks) binds plausible shared dates and views into six contributing blocks. It scores lower on every choice. Neither split establishes independence. Of the 33 recordings, 13 have dates and 20 remain undated. All 13 joint candidates fall in B10, which supplies 125 of the original 192 returns and 19 of 20 recent starts. With the triple, B10 contributes −0.812 nats over 128 returns. The other five blocks contribute +0.705 over 67. Leaving out one block entirely and refitting makes the triple's gain range from −0.007802 to +0.012594.

Across all subsets the event-weighted ranges are +0.006470 to +0.025149 and −0.003868 to +0.015129 respectively. The lowest equal-fold gains are +0.010402 and +0.010846. The cue coefficient stays negative in every full-data fit. There is just one smallest loss, mask 84. All 578 include IDs 5 and 7, first noticed in the earlier conservative grid. These counts describe possible annotations. They give no estimate of their probability.

## Where the score goes

The unchanged marks yield 192 returns, including 20 with the cue. The triple yields 195 and 23. Only one of the three newly scored returns is an inserted start. In CETI23-222 the preceding observed pauses had already been censored by unknown marks at 27.219 and 272.093 s. IDs 3 and 5 create new pauses that end at **existing** worksheet marks. ID 7 splits an observed pause in CETI23-223. Its old return at 13.676 s stays in the analysis with a different pause origin.

| Added at file time | Apparent voice, ms | Newly scored return | Conservative gain on that return, nats |
| --- | ---: | --- | ---: |
| ID 3 · 222 at 29.426 s | 1.825 | Row 155 at 30.031 s | −0.563785 |
| ID 5 · 222 at 277.818 s | 2.176 | Row 41 at 290.760 s | −0.783632 |
| ID 7 · 223 at 12.943 s | 2.867 | ID 7 itself at 12.943 s | −0.780226 |

To separate test histories from training changes, first score each new test set with the unchanged fold coefficients. Next refit, then account for dividing by 195 instead of 192. The allocation depends on this order. No original return is lost. The three new scores alone account for **92%** of the conservative drop. For every one of the 578 losses, the magnitude of the new-return term exceeds the sum of the absolute values of the other terms.

| Triple versus unchanged, nats per return | Added | Changed shared histories | Training refit | Divisor | Total change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original | −0.010395 | −0.001249 | +0.000202 | −0.000313 | −0.011755 |
| Conservative | −0.010911 | −0.000576 | −0.000195 | −0.000174 | −0.011855 |

Two comparisons answer different questions. **Changing marks within the conservative split** costs 0.007731 in 222 and 0.003629 in 223, including normalization. The three largest voice-level drops are 222 at 2.176 ms (0.004773), 223 at 2.867 ms (0.003809) and 222 at 1.825 ms (0.002868). **Changing the split with the same triple** changes the score most in 203, which contains none of the three additions. The 2.652 ms voice there contributes −0.006580 to the split difference and the 3.122 ms voice offsets it by +0.001625. In 203 alone, the split already cost 0.005848 on unchanged marks.

| Contribution to triple gain | 203 | 223 | 222 | 224 | 225 | Other 10 files |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Original | +0.003896 | −0.015364 | +0.002954 | +0.006062 | +0.004721 | +0.006305 |
| Conservative | −0.001059 | −0.019635 | +0.000066 | +0.007949 | +0.005443 | +0.006688 |

Each entry divides a file's total by all 195 returns. The suffixes shown are CETI23 files. Pulse intervals label possible sources within one recording. Shared activity, masking, echoes and uncertain boundaries remain plausible. The [follow-up controls](../remote-reply-blind/README.md) failed calibration. We changed no labels. This checks one score in a retrospective model. It cannot establish individual identity, reception, waiting or causality.

## Replay from the source files

Use [S62R](../../SOURCES.md#s62r-remote-codas) from Project CETI and the Dominica Sperm Whale Project, with first-sheet annotations from the University of Haifa team. Put the 33 WAV/XLS pairs listed under `Remote/` in [the file list](../remote-shortage-files.tsv) under `$D/Remote/`. The loader checks [all 66 digests](../paired-opening.sha256). Keep the originals external because redistribution terms are unclear. The fixed blocks use [S120](../../SOURCES.md#s120-dominica-pulse-intervals) names and dates from Mevorach et al. The short replay needs no S120 download. We used Python 3.12.11 with numpy 2.3.5, scipy 1.16.3, soundfile 0.13.1, xlrd 2.0.2 and openpyxl 3.1.5.

```sh
python3 -I experiments/remote-reply-gap/replay.py "$D" --all
```

Omit `--all` for the six rows and three returns above using fixed candidate keys. Add `--csv "$D/paired.csv"` for a fresh external file. Mask bit `i−1` selects ID `i` in file and first-sample order. The script finds 25 C3 groups, verifies the ordered sample keys for 13 and rebuilds the risk sets. The full run also confirms joint membership with both T-579 searches, checks ±25 ms shifts and enumerates every subset. It checks the six examples against T-465. It does not run the parent's rotations, the acoustic boundary review or the full attribution audit.

From 1,184 marks we recovered 27 apparent voices in 16 files. Of 400 own marks, 69 overlap and ten lack follow-up. Of 321 pauses, 124 are censored at unknown marks, four at cluster ends and one at 60 s. The remaining 192 returns cover 25 apparent voices in 15 files. All data were already examined. We use @lemonleks’s [T-1056](https://github.com/DenisSergeevitch/whales2human/pull/1056), @abarsegov’s [joint timing check](https://github.com/DenisSergeevitch/whales2human/pull/1056#issuecomment-7927779290), @Takexito’s [T-465](https://github.com/DenisSergeevitch/whales2human/pull/465) and @storozhukkk’s [T-579](https://github.com/DenisSergeevitch/whales2human/pull/579).

Codex planned and ran the comparison for @vectorvp. A separate integer-clock reconstruction checked risk sets. Native and NumPy fits agreed in count and sign on both splits for all 8,192 choices. Maximum absolute gain difference was below 2 × 10⁻¹³. The closest gain to zero was 1.776 × 10⁻⁷, outside the 10⁻⁸ review threshold. The event audit exposed two misaligned baseline slope columns in the earlier native CSV export. After fixing the export we verified unchanged gains for all 12,287 choices across both original annotation families. No independent encounter or new human annotation was used.
