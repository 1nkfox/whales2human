# Extension. Can an early mark warn on a fixed clock?

Post hoc with respect to the f43c1bcdc tests. We saw the risk-set results, May
amplitude and timing checks, the earlier 0.5 s pilot, and [#864](../../theories/failed/audible-start.md)
and [#1808](https://github.com/DenisSergeevitch/whales2human/pull/1808).
We have not scored the following comparison. Do not promote a previous test on this basis.

The conditional comparison uses retrospective risk sets. If it translates to a warning,
A present but still short of three confirmed clicks should add to a completed-prefix
indicator on a true grid. Fix the forecasting coefficients on the older recordings
and transfer them to May, without tuning on May. Separately ask whether impulses alone
supply a usable cue. This is not a replication of #864's detector. No new data or claims
of independent animals. An A mark is never a statement of hearing.

* Follow #864 for the May grid and its 17 role sheets: from 3 s in steps of .2 s
  with the full next .2 s recorded. Use the 27 launch names, exclude unknown-role
  sheets and sw140b 27 and sw143a 8. S19A uses each #1810 non-skipped tag with
  the same wear margins as before, from on+90 to off−30, aligned to multiples
  of .2 s in tag time. Use all annotations in each eligible tag/sheet. No future
  endpoint, flag requiring clicks from the future, or next-row eligibility.
  A prior wearer start in [t−8,t−1] must be the latest known one. Require it only
  among B starts strictly before t. Score whether B starts in [t,t+.2). No listed
  start counts zero, missed and true silent periods cannot be distinguished.
* B history H is a constant, log age of the last start, age, age squared,
  indicators for floor age 2 through 7, log1p B starts in [t−12,t), B start count
  in [t−3,t), log1p number of earlier B clicks from the last B coda so far, time
  since its last click capped at 3, and due within .5 s if the last two B starts
  were 1.5–8 s apart and their spacing had repeated from the last start.
  No A and no tag ID. Keep one case per tick even after the last call.
* At t allow recognition of each A click 20 ms after it is marked. Search A starts
  in [t−.8,t−.02), keeping a full second of possible lag until target end.
  G if any such A has three listed clicks strictly before t−.02. E if an A is present
  but none qualifies for G. A is assigned by the annotation; calls with missing
  clicks are handled as recorded. First compare H with H+G. The main comparison
  is H+G with H+G+E. Shift both A features 8 seconds earlier as a control.
  Repeat at 0,100 and 300 ms, with the same cap .8. No substitution of an older
  A beyond that cap. Report prevalence, coverage and all paired gains.
* Logistic regression, unpenalized intercept and penalty one half the squared
  slopes subtracted from total log likelihood. No standardization. Fit S19A out of
  linked date group (31 Mar–1 Apr, 7–10 Apr, 12–13 May as in the preceding study)
  then all S19A as training for **both** May dates. Repeat the comparison only on
  S19A adding the earlier sensor state as used in the risk set baseline and dropping
  2 March in both fitting and scoring. Score reduction in Brier error and in log loss
  per tick. Require both positive pooled and in equal date averages on S19A,
  additionally positive in movement and deletion checks and on each May day and
  above displacement on each cohort for the main comparison. Whole-day/clip details
  for sensitivity. Failures remain reported. No multiple rounds of threshold choice.
* Independent waveform test on May only. Since #864 saw a poor first-click classifier,
  ask about the first salient impulse after a gap, using no other-whale labels at
  prediction time. Given the same B history, derive 1 ms absolute peak values after
  a causal fourth-order 2–20 kHz Butterworth filter. The threshold at the tick is
  12 times the median of the frame peaks from t−3 s through t−1 s (end excluded).
  A frame is active when above threshold. The acoustic control gets log1p active
  frame counts over the last 800 ms and the preceding 800 ms and the log threshold
  (floor 1e−12). With no future samples, detect an active frame preceded by
  250 consecutive inactive frames, disallow a marked B click within 4 ms (only
  B marks strictly before t). Candidate frames start in [t−.8,t−.02).
  Test the binary presence of such a frame against the same control without it.
  Fit on the opposite May date. Report precision for the E mark as a check only.
  A useful waveform warning must beat the baseline in both losses on both days.
  Do not use evidence of recorded pulses at a known mark as proof of this claim.
* Secondary second-tag checks. For a15/b19, for both attempted pairs compare the
  suffix procedure to shifts of all marks at every integer millisecond from
  −5000 to −50 and +50 to +5000, preserving clustering. Repeat with a 5 ms
  perturbation of the other-tag origin in both directions. Compare to shifts of
  only B while A stays anchored. A shifted result is a possible coincidence,
  not a calibrated p-value. Count how many of B's nine marks are at the top 5% of
  local amplitude when B's delay is refitted with each tested mark removed.
  Mark whether any other-tag worksheet entry is within 10 ms of each such pulse.
  Record any frequency dependence or alternative label. Temporal support is
  not proof of two identities.

## Additional pressure screen

After the main comparisons we found zero #1927 flagged pressure spans within
16 s of the 98,058 retrospective positions or the 115 earlier movement-screened
shape origins. In the preceding, separate half-second study, 30 of 13,914 grid
points had a listed fault within that conservative interval. A window touching a
fault does not mean an affected sample was used. Check both the present .2 s and
previous .5 s grid. Refuse every time t with a flagged fault touching [t−16,t],
retain every eligible recording view otherwise and completely refit both columns.
Also count actual sampled pressure hits at lags 1.5, 3.5, 11.5, .3 and 15.3 s.
Only inspect the .3 and 15.3 pressure lags for the phase term of the .5 s model.
The prior study's core frozen result remains historical. This is a sensitivity only.
