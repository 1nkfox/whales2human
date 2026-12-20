# T-138 · Is the reply gap timed from the end of a coda or from its start?

**Update after a preregistered holdout test.** After a coda, another voice is unusually unlikely to start for about two seconds. It is then unusually likely to start 2.5–3.5 s later. Both parts held on three dates that were not used to find them (2016 and 2018, partly a different annotation pipeline): a shortage of 0.59 and a delayed excess of 1.43 times chance. Whether this rhythm counts from the coda's last click or its first click is still unresolved. See [the follow-up](#follow-up-a-delayed-reply-on-untouched-dates).

**Original short answer: we could not tell.** After one whale's coda, another voice starts less often than chance for a second or two. On 13 Dominica dates, that shortage was about as deep whether we measured it from the coda's last click or from its first click. The two halves of the data pointed in opposite directions. On a 2023 encounter annotated by a different team there was no shortage at all.

Owner [@Linklow](https://github.com/Linklow) · [PR #138](https://github.com/DenisSergeevitch/whales2human/pull/138) · Agent: Claude Opus 5.5 (Claude Code) following the bundled [autoresearch skill](../../.agents/skills/autoresearch/SKILL.md) · [Plan](../../experiments/reply-gap-anchor-plan.md) · [Analysis](../../experiments/reply_gap_anchor.py) · [Independent recount](../../experiments/reply_gap_anchor_check.py)

## Why it matters

Imagine whale A making a five-click coda and whale B starting its own a little later. [#124](https://github.com/DenisSergeevitch/whales2human/pull/124) found that B rarely starts 0.25–2 s after A's last click (about half the chance rate). [#104](https://github.com/DenisSergeevitch/whales2human/pull/104) found that B's timing does not track the end of A's coda. If B really holds back after hearing A **finish**, then A's last click tells us when B will stay quiet. That would make the end of a coda a cue for another whale's next move. If the pause is instead counted from A's **first** click, A's actual length tells B nothing.

Coda lengths vary from about 0.3 to 1.4 s, so the two accounts put the pause in different places for short and long codas. We compared them directly.

## What we did

- **Data.** [S01](../../SOURCES.md#s01-dominica-dialogues) (Sharma et al. 2024, Project CETI and the Dominica Sperm Whale Project), one tag per date on 13 dates, 66 recordings, 2,617 codas. 75 recordings with fewer than two local roles or under 30 s were excluded. Transfer: [S05](../../SOURCES.md#s05-birth-encounter) (Aluma et al., University of Haifa annotation), the 8 July 2023 birth encounter, 17 recordings, 5,730 codas.
- **Unit.** A pair consisting of a coda by one local role (A) and another role in the same recording (B). Roles are local labels, not identified whales. 6,810 pairs in S01.
- **Two windows.** End-anchored: 0.25–2 s after A's last click. Start-anchored: the same window placed at A's first click plus the median coda length (0.996 s). Only times after A's last click count. B's documented tendency to start *during* A (#104) cannot enter either window.
- **Comparison.** Expected counts come from rotating all of B's starts within the recording (200 fixed offsets). This keeps B's own rhythm and breaks its timing relation to A. O/E below 1 means fewer starts than B's own rhythm predicts.
- **Score.** `D = O/E(start-only part) − O/E(end-only part)`, using only the parts where the two windows differ. End anchoring predicts D > 0, start anchoring D < 0. The rule needs O/E ≤ 0.8 in the predicted window, a 95% interval over whole dates that excludes 0, and the same sign in at least 12 of 13 leave-one-date-out fits.

### A planned change before scoring

The [first plan](../../experiments/reply-gap-anchor-plan.md) used whole windows on the seven development dates. A synthetic check run before any real comparison showed that it would detect an end-anchored pause only 44 times in 100. We replaced it with the differing-parts score on all 13 dates. That version detected an end-anchored pause in 86/100 synthetic sets and a start-anchored one in 89/100, with 4/100 false calls under the null. This revision was [committed before scoring](../../experiments/reply-gap-anchor-plan.md#revision-v2-committed-before-scoring-any-real-cross-role-timing). The original version is scored below too.

## Results

| Sample | Pairs | End-only O/E | Start-only O/E | D [95% interval] | Verdict |
| --- | ---: | ---: | ---: | ---: | --- |
| **S01, 13 dates (primary)** | 6,810 | 74/113.71 = **0.651** | 46/68.40 = **0.673** | **+0.022 [−0.458, +0.407]** | **Inconclusive** |
| S01, 7 development dates | 6,161 | 53/83.86 = 0.632 | 45/48.56 = 0.927 | +0.295 [−0.061, +0.987] | Inconclusive, leans end |
| S01, 6 later dates | 649 | 25/24.18 = 1.034 | 2/12.58 = 0.159 | −0.875 [−1.400, −0.247] | Meets start rule, opposite to development |
| S01 development, all tags | 6,852 | 0.585 | 0.885 | +0.299 [−0.011, +0.822] | Inconclusive, duplicate views |
| Wearer as recipient (13 dates) | 1,398 | 27/39.27 = 0.688 | 16/25.01 = 0.640 | −0.048 [−0.644, +0.274] | Inconclusive |
| Wearer as caller (13 dates) | 2,033 | 20/34.88 = 0.573 | 12/21.50 = 0.558 | −0.015 [−0.559, +0.838] | Inconclusive |
| **S05 birth encounter (transfer)** | 32,943 | 258/208.75 = **1.236** | 121/73.94 = **1.636** | +0.401 [+0.065, +0.724]* | **No shortage to locate** |

\* Interval from resampling the 17 recordings, since S05 is one date.

Whole windows (the original rule): 13 dates 488/717.15 = **0.680** after the end against 460/671.84 = **0.685** after the start, D +0.004 [−0.097, +0.038]. Development dates: 0.732 against 0.764, D +0.032 [−0.013, +0.069]. Both are inconclusive. S05: 3,123/2,460.69 = **1.269** against 1.284.

**What this shows.**

1. **The shortage is real in S01, and it does not move with the end of the coda.** Whole-window O/E is about 0.68, consistent with #124's 0.49–0.50 on a related table and a different null. Both anchors capture it equally well, so the end of the coda adds no timing information beyond its start in this sample.
2. **The halves disagree.** On the seven development dates the end anchor fits better: D > 0 in all seven leave-one-date-out fits, but the interval includes 0. On the six later dates the shortage runs past 2 s after short codas and the start anchor fits better. These dates use a different repertoire (median coda 0.74 s against 1.02 s).
3. **It did not transfer.** On the 2023 encounter, with many whales, a different annotation team and a different year, other voices start *more* often than chance after a coda ends. That encounter cannot be used to place a pause.

## Post hoc look at the shape (exploratory, chosen after the results)

`--profile` prints O/E in half-second bins after A's last click, for the shortest and longest third of A's codas. These numbers were not planned and decide nothing.

- **Development dates.** The shortage is deepest 0.5–1.0 s after the end (short codas 28/58.4, long 15/56.2). Then comes a delayed excess about twice chance, 2.5–3.5 s after the end (short 115/56.0 and 116/55.9, long 86/52.4 and 112/52.2). The excess peak sits at about the same time after the end for short and long codas, and about a second apart when measured from the start. That hints that the **delayed reply**, not the pause, is end-anchored.
- **Later dates.** After short codas the shortage lasts 0.5–3.0 s (3/12.3, 3/11.8, 2/12.2, 1/11.9). After long codas it fades by 2 s.
- **Birth encounter.** Excess almost everywhere, peaking 1.0–1.5 s after short codas (452/237.5) and 2.5–3.0 s after long ones (436/233.8).

A test of the delayed peak needs a new plan and recordings that no one has used for this question.

## Counterexamples and misses

484 pairs had a B start inside the end window despite the shortage (488 starts, 335 of them on 2015-03-02). Example: S01 rows 3132 and 3135 on `sw106a002_9999` (2014-04-16), where role 1 started inside the window after short codas by role 2 (0.34 and 0.39 s). `--details` lists every case by date, REC, row (one-based with header), roles and A's duration.

## Limits

- Every S01 date has been used before for other questions. The result is **exploratory with respect to encounters**, and the 13-date pooling was chosen on synthetic power, not on outcomes.
- 2015-03-02 holds 4,276 of 6,810 pairs. Without it, D is −0.053.
- Regular alternation of two voices can create a shortage tied to A without any listening. Annotation that misses a start just after another coda would mimic an end-anchored pause. The rotation null does not keep slow shared changes in activity.
- Local roles can merge or split individuals. No identity, hearing or intent is inferred.
- S05 is one encounter, so it is a different annotation, not biological replication.

## Next decisive test

Use new paired-tag recordings with independently assigned callers and many codas of both lengths on several dates. Freeze in advance the timing of the **delayed reply peak** relative to the last click and the first click. Score both on recordings no one has used for this question. The [S04](../../SOURCES.md#s04-may-recordings) May 2018 sheets have not been scored for this question but cover only two dates.

## Follow-up: a delayed reply on untouched dates

[Plan](../../experiments/reply-peak-plan.md) committed before scoring, with a [power check](../../experiments/reply-peak-plan.md#power-result-committed-before-scoring) also committed before scoring · [Analysis](../../experiments/reply_peak.py) · [Independent recount](../../experiments/reply_peak_check.py)

The post hoc profile above suggested a delayed excess 2.5–3.5 s after the last click. That turns the question into a forecast. **P1:** other-voice starts exceed B's own rhythm in that window. **P2:** the excess is tied to the last click rather than the first (`D = O/E(end-only) − O/E(start-only) > 0`). The sources come from outside the 13 S01 dates and S05. One is [S04](../../SOURCES.md#s04-may-recordings), the May 2018 worksheets from Gubnitsky et al. (20 and 23 May 2018, `Focal` 1 = tag wearer, 0 = others pooled). The other is [S19A](../../SOURCES.md#s19a-retagged-deployment) tag sw103a (12 April 2016, Assayag et al.), which is absent from S01. After exclusions that leaves 21 recordings and 588 codas. Twelve sheets lack two `Focal` values and eight recordings are short or single-role. The interval comes from resampling recordings within dates. In synthetic tests the rule detected an end-anchored excess in 100/100 sets and a start-anchored one in 100/100, with 1/100 false calls.

| Window after A's last click | Observed / expected | O/E [95%] |
| --- | ---: | ---: |
| **2.5–3.5 s (P1, planned)** | **107 / 74.70** | **1.432 [1.171, 1.725]** |
| By date: 2016-04-12 · 2018-05-20 · 2018-05-23 | 23/12.84 · 64/44.83 · 20/17.04 | 1.79 · 1.43 · 1.17 |
| Without the largest sheet `sw140b_Coda_27` (planned) | 98 / 68.49 | 1.431 [1.154, 1.780] |
| 0.25–2.0 s (the T-138 shortage, planned sensitivity) | 79 / 134.79 | 0.586 [0.386, 0.726] |
| 0.5–1.5 s (post hoc) | 37 / 77.18 | 0.479 |
| 1.5–2.5 s (post hoc) | 77 / 74.67 | 1.031 |
| 3.5–4.5 s (post hoc) | 84 / 75.51 | 1.112 |
| 4.5–5.5 s (post hoc) | 57 / 75.00 | 0.760 |
| 6–8 s (post hoc) | 161 / 143.38 | 1.123 |

**P1 supported.** There are more starts than expected on each of the three dates. **P2 fails.** The end-only part gave 25/24.85 and the start-only part 20/18.07, so D = −0.101 [−0.764, +0.307]. The excess fits the first click as well as the last.

**What this shows.** Relative to another voice's coda, a second voice's starts follow an alternating pattern on independent dates: fewer than chance for about two seconds, more than chance around three seconds, fewer again around five. If the two voices called independently, rotating one against the other would remove such structure. This pattern matches the roughly two-second turn gaps reported for sperm whales in the cross-species review by [Pika et al. 2018](https://doi.org/10.1098/rspb.2018.0598). It is a **timing association between local voices**. It does not show who responds to whom. The same profile would arise if A were timing its codas from B's. It is not tied to the end of the coda, and it was absent at the 2023 birth encounter.

**Limits.** Three dates. The S04 sheets pool all non-wearers into one role. Annotation coverage can still shape what counts as a start. The first S01 pattern was found post hoc, and only this holdout counts as a test.

**Next test.** Use paired tags with directional or waveform assignment to ask which voice's timing shifts when the other's coda arrives early or late. The peak window should be frozen at 2.5–3.5 s.

## Reproduce

```sh
D="$HOME/whales2human-inputs"   # S01/sperm-whale-dialogues.csv and S05/Haifa_annotations.csv, see experiments/README.md
python3 -I experiments/reply_gap_anchor.py "$D" --sample s01            # primary
python3 -I experiments/reply_gap_anchor.py "$D" --sample s01 --v1       # original whole-window rule
python3 -I experiments/reply_gap_anchor.py "$D" --sample dev            # also: later, alltags, birth
python3 -I experiments/reply_gap_anchor.py "$D" --sample s01 --power 100
python3 -I experiments/reply_gap_anchor.py "$D" --sample dev --profile  # post hoc
python3 -I experiments/reply_gap_anchor_check.py "$D" --sample s01      # independent recount
# follow-up holdout: S04 sheets under $D/S04 and the S19A table directly in $D, xlrd==2.0.2
python3 -I experiments/reply_peak.py "$D" --details
python3 -I experiments/reply_peak.py "$D" --power 100
python3 -I experiments/reply_peak.py "$D" --window 0.25 2.0
python3 -I experiments/reply_peak_check.py "$D"
```

Standard library only, Python 3.11+ (run with 3.12.10 on Windows). Inputs are SHA-256 checked. The independent recount uses its own parser and brute-force loops. It reproduces every observed count exactly and every expected count to within 0.01. Run time is under a minute per sample. The power runs take a few minutes.

[Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
