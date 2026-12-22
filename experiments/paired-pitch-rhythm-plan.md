# Do evenly spaced clicks predict a shared pitch rhythm?

22 December 2026 · @vicistomin with OpenAI Codex · [T01](../theories/current/dive-intention.md) · Exploratory, written before scoring this contrast.

On the same [Dominica encounters](../tools/encounter-register.md) where [#1361](../theories/failed/even-pitch.md) lost by pulling the other whale's **angle** toward the caller's, test whether the **timing of rises and falls** transfers after removing each tag's trend and amplitude. Two animals could rock together while pointing in different directions. Or both may just keep their own rhythms. [#653](../theories/failed/pitch-continuity.md) tested disruption of one wave, [#1335](../theories/failed/swim-rhythm.md) found that other calls also aligned to strokes, and [#132](../theories/failed/pitch-delay.md) warns about restricting the frequency range.

## Inputs and selection

Reuse the [#436 pairing](paired_swing.py) and [#1361 preparation](even_pitch.py) on [S19A](../SOURCES.md#s19a-retagged-deployment) and [S06 v2](../SOURCES.md#s06-depth-and-posture), staged as in [paired swing](README.md#paired-swing). The previously reported 158 links, common regular openings, #1361 errors and prior uses including #1262 are known. Check 24, 8, 78, 48, 0 directed links respectively before extending. All dates are exposed. No new test reservation.

| Date | Tags compared | Split |
| --- | --- | --- |
| 2014-04-29 | 119a/b | group 1 |
| 2015-03-19 | 078a/c | group 2 |
| 2015-03-31 | 090a/b | group 3 |
| 2015-04-01 | 091a/b | group 3, spent |
| 2016-05-12 | 133a/b | spent, no compatible roles expected |

Keep all views, including 078b and overlapping S01 and excerpt data, with their dates. Only the listed paired marks enter. Give the consecutive dates one vote in case an encounter crosses midnight. Wearers can recur across groups. Use each local first click and the [unshifted April coda clock](../theories/current/coda-clock.md). Full call links, whole-record offsets and focal credits are retrospective. A is credited on its own tag and marked nonwearer on B's. Neither attachment, a direct path, reception nor synchrony of sensor clocks is established. Use the existing release guards. This tests recorded pitch, not a fluke stroke or intent.

## Fixed forecasts

1. Issue one second after B's first marked click. Require the third click by then on B. In onset order keep the earliest eligible issue per B and wait at least five seconds for the next. Use finite pitch and pressure histories, indexing at 10 Hz with time zero at sample 0. Check follow-up only after spacing. Report losses by opening class. Do not select on future movement or later calls. Regular means the first two intervals on B differ by at most 20% of their mean, as in #1361.
2. Fit each tag separately on 120 samples strictly before its cutoff. A stops at A's first click, B at issue. Use degrees. Fit a straight line plus sine and cosine by least squares over 0.15 to 0.45 Hz in .01 Hz steps. Minimize history squared error, lower frequency first on ties. Use all fits in the main comparison. A flat forecast or target after detrending (norm below 1e−10) is unscorable. No fitting across events.
3. Forecast B's first 50 samples at or after issue. Project both fitted waves there, aligning elapsed time since each local first click and retaining fractional sample offsets. Remove a separate least-squares line and divide by Euclidean norm for each forecast and B's observed trace. Score their dot product (correlation, higher is better). Compare B alone with a normalized mixture of 80% B and 20% A **only after regular openings**. Otherwise keep B. Hide all later samples when reconstructing forecasts.
4. Score on identical rows. Average within date, then equally within group and across groups. Report daily scores, omissions of each group, two individual examples and the number of predictions changed. Compare always mixing, mixing with the opposite phase (subtract A), and repeating both forecasts and targets 20 seconds earlier using the actual opening labels as a placebo. Repeat with A's forecast evaluated half a second earlier and later, after excluding either view's competing marks within 3 ms, and on pairs where both fits have amplitude ≥0.5° and explain ≥40% of detrended history variation. Report subset support and abstain on a full comparison if any scored date disappears.
5. Rotate A's predicted curves among cases in order within date and direction, leaving the real flags, B and outcomes fixed. Separately rotate flags instead. For each comparison use 999 sets of independent uniform cyclic offsets including zero, sorted group keys, Python Random seed 1361 reset per comparison, drawing even for singletons. Give the add-one fraction matching or beating the observed gain. These are alignment checks, not exact probability tests.

## Decision

Require four scored dates, ≥30 cases and ≥20 regular updates. Otherwise inconclusive. Retire this fixed adjustment if its primary gain is nonpositive. For a candidate require gain ≥.02 correlation, positive after each group omission and both half-second shifts, greater gain than the earlier placebo, opposite phase and always mixing, and both rotation fractions ≤.05. Require at least ten irregular cases before interpreting specificity. Other positive outcomes remain inconclusive. No threshold tuning. Check results with a second implementation. Only a new paired encounter with known sources could confirm the pattern.

Replay from the repository root with `python3 -I -B experiments/paired_pitch_rhythm.py "$D" --details`. Keep source data and per-call output outside Git.

## After the primary score, 22 December 2026

The planned mixture lost .025446 correlation and the opposite-phase control gained .016084. Keep the failed prediction. Before testing that control further, specify the same 20-second earlier comparison and the same two rotation checks for the negative sign. Also show how its gain changes if the two deployment pairs sharing a wearer code are omitted together, for each repeated code. These are post hoc checks for a misleading control. The sign was noticed on these data and cannot establish a second finding.
