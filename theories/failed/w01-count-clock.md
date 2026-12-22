# Does the W01 trigger add to a counting and duration clock?

[NEW] · PR number not yet assigned · @aklto with Claude Code (Claude Opus 5.5) · 22 December 2026 · exploratory reanalysis of reused recordings

[Plan](../../experiments/w01-count-hazard-plan.md) (committed before any fit) · [Replay](../../experiments/README.md#w01-against-a-counting-and-duration-clock) · [Independent recount](../../experiments/w01_count_hazard_check.py) · [Post hoc diagnostics](../../experiments/w01_count_hazard_diag.py)

**The planned claim failed: we could not show that the 100 ms trigger
adds to a counting and duration clock.** The clock is a learned
"listener" that counts clicks and tracks elapsed time and recent tempo.
It does not treat 100 ms as special. Trained on the Dominica development
dates and tested on Pacific dates, adding the
[W01](../../discoveries/closing.md) trigger changed the held-out loss by
−0.050 bits per coda. Fitted on other Pacific years instead, it changed
it by +0.026 bits (1.0%). **Neither split is distinguishable from
zero.** Both 95% intervals include zero, by date and, after review, by
whole year. The formal FAIL rests on the negative sign in split A. That
split also mixes in a base-rate shift: W learns 71/74 hits in Dominica
and is overconfident on Pacific triggers. A post hoc change in
regularisation flips both signs. On these archives the trigger adds **no
stable information** beyond such a clock. W01 stays a transferred
timing forecast, and its strongest rival is not ruled out.

## The question

W01 says that in an eligible rapid coda, the first gap of at least 100 ms
ending at click nine or later leaves at most two more marked clicks. Its
published comparison matches peers on click number, elapsed time and
pace. [#184](https://github.com/DenisSergeevitch/whales2human/pull/184)
shows that much of the Pacific advantage comes from lengths where a miss is
impossible. Here the rival is a listener who keeps counting. It hears
the long gap only as extra elapsed time. Can the W01 trigger improve
that listener's forecast on dates it never trained on?

## Method

- **Unit**: the annotated coda, selected exactly as in `closing.py`
  (opening screen, Dominica cross-tag duplicate filter, seven development
  dates). No caller identity or listener is involved.
- **Opportunity**: every click j ≥ 9 up to and including W01's first
  trigger, or the last click when it never fires. The outcome is whether
  at most two clicks remain. Features use only gaps ending at or before
  click j.
- **R1**: click-number bins, log opening pace, log elapsed time to click
  j−1, log previous gap, log mean of the three previous gaps.
  **R2 (primary rival)**: R1 plus log elapsed time through click j.
  **W**: R2 plus the 100 ms indicator. **C** (diagnostic): R2 plus log
  current gap. Logistic regression with ridge 1 on standardised features
  from training data only.
- **Score**: per-coda sum of log loss in bits, codas averaged within
  date, dates equally weighted. Gain = R2 loss − W loss.

| Split | Codas / opportunities / dates | R1 | R2 | W | C | Gain R2−W | 95% date bootstrap | Omit one date | Dates won/lost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: |
| A. [S01](../../SOURCES.md#s01-dominica-dialogues) → [S02](../../SOURCES.md#s02-pacific-codas) | 354 / 970 / 56 | 3.18718 | 3.00358 | 3.05326 | 3.03537 | **−0.04967** | −0.20568 to +0.09799 | −0.08717 to −0.00748 | 27/29 |
| B. S02 leave one year out (14) | 354 / 970 / 56 | 2.77994 | 2.59794 | 2.57179 | 2.62312 | **+0.02615** | −0.04634 to +0.10322 | +0.00803 to +0.04528 | 28/28 |
| C. S01+S02 → [S03](../../SOURCES.md#s03-galapagos-codas) (secondary) | 18 / 30 / 8 | 1.67423 | 1.65425 | 1.69818 | 2.07756 | −0.04393 | −0.11838 to +0.02545 | −0.06694 to −0.01588 | 3/5 |

In split B, removing the Galápagos 2013 dates leaves +0.00561 and
removing Ogasawara 2007–2008 leaves +0.02499. In A these are −0.07979 and
−0.03393. Under the plan, a gain ≤ 0 in either A or B is a **FAIL**. The
separately written recount reads the CSVs itself and fits with SciPy
L-BFGS rather than Newton steps. It reproduces every loss above to five
decimals and the verdict.

Single dates dominate in both directions. In A, 2000-10-03 contributes
−2.37 and 2014-05-09 −1.64. Meanwhile 1987-03-09 gives +2.01 and
1989-05-03 +1.48. Run with `--dates` for all 56.

## What the trigger does carry (post hoc, not rescue)

These diagnostics were run after the frozen verdict.

- Adding the trigger to **R1**, which lacks elapsed time through the
  current click, gains +0.02964 (A) and +0.12224 (B) bits per coda.
  Going from R1 to R2 gains about 0.18 in both. Most of what the long gap
  says is already in "how long the call has lasted", which a counting
  listener has without a threshold.
- At the 285 Pacific trigger clicks, 94.0% end within two clicks. R2
  gives them 0.895 (A) and 0.886 (B) on average. W gives 0.975 (A),
  overconfident after the 71/74 Dominica training rate, and 0.929 (B).
- Ridge 0.1 instead of 1 gives gains of −0.03296 (A) and −0.00150 (B).
  Ridge 10 gives +0.05391 and +0.08766. The sign depends on a tuning
  choice. Neither is a confirmatory result.

## After review (post hoc)

A blind review raised four points. The [review script](../../experiments/w01_count_hazard_review.py)
is built only on the separately written checker, not on the main scorer.
It recomputes every safeguard and diagnostic above and gives the same
numbers: omit-one-date ranges, block omissions, dates won and lost, the
1% rule, R1 plus trigger, trigger-click calibration, ridge 0.1 and 10,
and the 71/74 Dominica training rate. It also adds two checks.

- **Whole-year bootstrap.** Adjacent dates of one encounter are not
  independent, so we resampled the 14 Pacific years with replacement
  (9,999 draws). The 95% intervals are −0.17779 to +0.07021 (A) and
  −0.04259 to +0.09272 (B), again including zero.
- **Coda weighting.** Weighting codas rather than dates equally gives
  −0.04519 (A) and +0.00773 (B). Eighteen of the 56 Pacific dates have
  a single coda, and they drive the largest date swings.
- **Training favours W in A.** Split A trains on the W01 development
  dates, where the 100 ms threshold and opening screen were chosen. That
  favours W, and it still did not gain. The plan names seven development
  dates, but only five have eligible codas.
- **Not separated.** No control here separates missing information from
  calibration shift in split A. A recalibrated comparison would need
  Pacific data to set the intercept, so it belongs in a new plan.

## Coverage: two more catalogues cannot test W01

[S782M](../../SOURCES.md#s782m-mediterranean-dialects) (Hersh et al.,
Mediterranean) lists at most ten clicks. It has 9 W01-eligible codas,
all triggered, all correct by length. [S28V](../../SOURCES.md#s28v-caribbean-repertoires)
(Vachon et al., Caribbean) lists at most twelve clicks. It has 161
eligible codas, 12 triggered, 0 misses. A miss there needs a trigger at
click nine on a twelve-click coda. This matches the ceiling noted for
`DominicaCodas.csv` in [#1029](https://github.com/DenisSergeevitch/whales2human/pull/1029)
and [#93](https://github.com/DenisSergeevitch/whales2human/pull/93).

## Limits

- The recordings, W01 outcomes and earlier comparisons were all known.
  This is a new rival on reused data, not a replication.
- The target is the annotation boundary. A consistent cutting rule (T03)
  remains a separate rival that neither model addresses.
- Dates are the grouping proxy. The same animals can recur across dates
  and years. Dominica trains on only 115 codas on five dates.
- The rival models are simple parametric logistic models. A richer
  counting listener could do better or worse. The ridge sensitivity
  shows the comparison is not robust to that choice.
- No listener, intention or word for "finished" is implied.

## Next test

Freeze R2 and W, with ridge and features fixed, before scoring new
continuous recordings. Use independently and blindly annotated codas
of 13 or more clicks from dates outside S01–S05. Score the same
opportunities. Long codas are needed because shorter catalogues cannot
produce a miss.

Related: [#46](https://github.com/DenisSergeevitch/whales2human/pull/46) (the clan split that names the Galápagos 2013 and Ogasawara blocks), [#78](https://github.com/DenisSergeevitch/whales2human/pull/78) (W01 on retagged Dominica annotations of the same encounters), [#142](https://github.com/DenisSergeevitch/whales2human/pull/142) (encounter register for spent dates), [#184](https://github.com/DenisSergeevitch/whales2human/pull/184) (length split), [#154](https://github.com/DenisSergeevitch/whales2human/pull/154) (threshold sensitivity), [#206](https://github.com/DenisSergeevitch/whales2human/pull/206) (batch vs clan), [advance warning](advance-warning.md) (count-only alarm, stricter target).
