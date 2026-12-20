# Does a coda from a larger whale bring a faster reply from the tag wearer?

[T-PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · @OWNER with Claude Code
· [Plan](../../experiments/size-reply-plan.md) · [Replay](../../experiments/README.md#size-and-reply)

**Retire this prediction.** Inside a sperm whale's head, each click
echoes between two air sacs. The resulting pulse interval (IPI) grows
with head and body length ([Gordon 1991](../../SOURCES.md#s91g-pulse-interval-size)).
We compared each non-wearer coda heard on a tag with the wearer's own
IPI and asked whether a **larger** caller makes the wearer more likely to
start a coda within 3 s. It does not. On the seven development dates the
wearer started within 3 s after **13 of 52** larger-caller codas and
**106 of 252** smaller-caller codas. The tag-stratified risk difference
was **−0.185** (date bootstrap 95% −0.477 to −0.023). Adding the cue to a
timing and wearer-size baseline changed the date-mean Brier score by
**−0.000030**, and the larger-caller coefficient was negative in **6 of 6**
folds.

The association runs **opposite** to the frozen prediction, so it is a
failure, not support. The reverse direction was not predicted and is
reported only as an exploratory observation for a new frozen test.

## What was tested

- **Data.** The Dominica Sperm Whale Project recordings retagged by
  Assayag et al. ([S19A](../../SOURCES.md#s19a-retagged-deployment)),
  with each tag's date taken from the S01 `DominicaCodas.csv` `Date`
  column ([S01](../../SOURCES.md#s01-dominica-dialogues)). Primary: the
  [seven development dates](../../experiments/README.md#which-recordings-count).
  The spent later dates were scored once as a secondary.
- **Cue.** A non-wearer coda (`Focal` = 0) on the wearer's tag. Its median
  IPI is compared with the median IPI of the wearer's latest five
  finished codas in the same recording. Larger: more than 0.10 ms above.
  Smaller: more than 0.10 ms below. Within ±0.10 ms we abstain, because
  such a coda may be the wearer's own or an echo.
- **Prediction time.** The end of the cue coda (its last click).
- **Outcome.** An annotated wearer coda starting within 3 s. "No start"
  requires the annotation of that recording to continue past the 3 s
  horizon. Otherwise the outcome is unknown and is bounded, never coded
  as silence.
- **Baseline (rivals).** Exchange timing: time since the wearer's last
  coda, the cue's delay after it, finished codas by each side in the last
  30 s and the cue's click count. Wearer size: the wearer's own IPI.
- **Score.** Ridge logistic regression (λ = 1), leave one date out,
  date-mean Brier gain. The raw contrast is a Mantel–Haenszel difference
  stratified by tag view (one wearer on one date).

## Who qualified

Every feature and eligibility rule uses codas that had finished by the
prediction time. The one exception is the maintainer's block on
duplicate rows inside the 3 s target, counted separately.

**Cross-view duplicates.** On each date every wearer coda was compared
with every coda on the other tags (equal click count, every gap within
2 ms). This flagged 457 rows on both sides, 281 of them wearer rows.
Blocking every case whose 30 s history or 3 s target touched a flagged
row removed **66 development cases** (65 history, 1 target) and 32 later
cases.

| Development candidates (non-wearer codas) | Count |
| --- | ---: |
| No wearer coda finished in the last 30 s | 863 |
| Cue overlaps the wearer's last coda | 267 |
| Wearer already calling during the cue | 220 |
| No IPI | 1 |
| Caller within 0.10 ms of the wearer | 152 |
| Duplicate in history | 65 |
| Duplicate in target | 1 |
| **Retained** (304 known outcome + 3 unknown) | **307** |
| **Total** | **1,876** |

Later dates: 634 candidates = 54 retained (48 known, 6 unknown) + 157 on
sw133b (no focal label) + 423 other exclusions.

## Result beside the comparison

| Tag view | Wearer IPI (ms) | Larger: replies | Smaller: replies |
| --- | ---: | ---: | ---: |
| 2014-04-16 sw106a | 2.900 | 0/10 | 2/8 |
| 2014-04-16 sw106b | 2.483 | 2/2 | – |
| 2014-04-24 sw114b | 3.463 | – | 4/6 |
| 2015-03-02 sw061b | 3.083 | 6/18 | 79/192 |
| 2015-03-19 sw078a | 3.258 | 1/13 | 8/10 |
| 2015-03-19 sw078c | 2.958 | 1/1 | 1/2 |
| 2015-03-26 sw085a | 3.308 | 2/7 | 9/21 |
| 2015-03-31 sw090a | 3.458 | – | 3/10 |
| 2015-03-31 sw090b | 3.346 | 1/1 | 0/3 |

2014-04-29 contributed no retained case. The four tag views with at
least five codas of each class all go the same way: fewer wearer starts
after a larger caller.

| Check | Value |
| --- | --- |
| Date-mean Brier gain (6 scored dates) | −0.000030, positive on 5/6 |
| Larger-caller coefficient | negative in 6/6 folds |
| MH difference, tag-stratified | −0.185 (date bootstrap 95% −0.477 to −0.023) |
| MH difference, date-stratified | −0.167 |
| Within tag-and-REC shuffle | p = 0.829 |
| Dominant date 2015-03-02 (210 cases) dropped from training and testing, refit | gain −0.0074, coefficient negative in 5/5 folds, MH −0.290 |
| Unknowns coded as starts / as no start | gain −0.0015 / +0.0007; MH −0.163 / −0.199 |
| Spent later dates (48 cases, 7 dates) | gain −0.0166, MH +0.328 on very small strata |
| Post hoc: exact thresholds (`--strict`, 6 boundary labels change) | larger 14/56 vs smaller 106/253, gain +0.000061 with coefficient negative in 6/6 folds, MH −0.182, verdict still fails |

The model gained on five dates only because it learned the negative
sign. Under the frozen rule a gain earned in the opposite direction is
not support, and the MH difference ≤ 0 alone classifies the test as
**fails**. A synthetic data set in which larger callers lower the reply
rate is classified `fails` by the same code, and a forward one
`supported`.

A descriptive check (not scored) points the same way: the first later
annotated coda was another non-wearer start within 3 s after 11/52
larger-caller cues and 93/252 smaller-caller cues. Larger-caller codas
were also followed less often by another whale calling first.

## Counterexamples and ambiguity

- sw106b (2014-04-16) replied after both of its larger-caller codas, and
  sw078c and sw090b each replied after their single larger caller.
- The larger-caller class is narrow on some tags: on sw078a, 13 codas
  fall in only 2 caller IPI bins of 0.1 ms. The cue there may measure
  one or two individuals rather than size.
- 152 development codas lay within 0.10 ms of the wearer and were not
  used. Some may be other whales of the wearer's size.

## Independent check

A separate agent wrote `experiments/size_reply_check.py` from the frozen
plan alone, without reading the scorer. It uses only the Python standard
library, its own CSV parser, Gaussian elimination and Newton solver, with
the same model, penalty scaling, loss and features. Both scripts give the
same disposition to all **2,510** candidate codas, and every Brier score,
gain, coefficient, MH difference, bound and dominant-date value agrees to
nine printed decimals (difference below 1e-9). This checks the
calculation on the same recordings. It is not a replication.

## What this cannot exclude

- **Distance.** A tag records IPI from distant whales as well as close
  ones. If larger-IPI codas came more often from farther animals or from
  another unit, fewer replies would follow regardless of size. The table
  has no range or received level to separate these.
- **Individual identity.** With few distinct callers per tag, the
  contrast may reflect who the larger whales were.
- **Annotation.** A tag shows what reached it and what annotators marked.
  It does not show what the wearer attended to.
- The reversed association is consistent with wearers answering smaller
  (younger) companions more readily, or with the distance account above.
  Neither is identified by this test.

## Next decisive test

Freeze the reversed direction (smaller caller → more wearer starts) and
test it on new paired-tag dates, where the caller is another tag's wearer
with its own IPI and depth, so size and distance can be measured
separately.
