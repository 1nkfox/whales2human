# A caller's coda vowel did not predict the other tagged whale's next vertical move

[T-244 · [#244](https://github.com/DenisSergeevitch/whales2human/pull/244)](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM)
· @Takexito with Claude Opus 5.5 · 2026-12-20 · exploratory
· [frozen plan](../../experiments/vowel-move-plan.md) · [scorer](../../experiments/vowel_move.py)

**Not supported.** When one tagged whale made a coda, its spectral category
(*a* or *i*) did not improve a forecast of how far a second tagged whale
moved up or down over the next 10 seconds. The forecast already knew both
whales' recent movement and the coda's rhythm. Adding the category changed
held-out squared error by **−0.0226 m²** averaged over four dates. It helped
on 2 of 4 dates. In the label shuffle, 403 of 999 shuffles did as well
(p = 0.404). With the automated labels it helped on 1 of 4 dates
(−0.0687 m², p = 0.950).

On two dates the recipient went deeper after *a* than after *i*. But it
was already doing so in the 10 seconds **before** the coda ended, by almost
the same margin. That pattern is consistent with a shared state, such as
the pair descending together while the caller used *a*. It does not show a
response to the sound.

## The test

- **Caller A**: the wearer of one tag. Its coda's spectral category comes
  from Beguš et al.'s hand labels for that wearer's own codas
  ([S58B](../../SOURCES.md#s58b-spectral-labels), `codamd.csv` `handv`).
  The letters name spectral categories only. They make no claim about
  human vowels or meaning.
- **Recipient B**: the wearer of another tag on the same date. Its depth
  and pitch come from its own 10 Hz (one 12.5 Hz) sensor record in Jacobs et al.
  ([S06](../../SOURCES.md#s06-depth-and-posture)).
- **Timing and roles**: Assayag et al.'s retagged table
  ([S19A](../../SOURCES.md#s19a-retagged-deployment)). Dates come from the S01
  `DominicaCodas.csv` `Date` column ([S01](../../SOURCES.md#s01-dominica-dialogues)).
- **Roles are fixed by tag.** Neither timing nor category is used to decide
  who called. A recorder hearing a coda does not show that B heard it. The
  distance between the two whales is unknown.
- **Prediction time**: A's last click. Only sensor samples up to that moment
  and codas that had **ended** by then enter the features.
- **Outcome**: B's depth 10 s later minus its depth now (primary).
  The secondary outcome is B's absolute pitch change over 5 s.
- **Baseline**: B's depth, previous 10 s displacement, pitch and previous
  5 s pitch change. A's depth and previous 10 s displacement. A's
  rhythm type (1+1+3 or not) and click count. A's and B's coda counts in
  the previous 30 s. This is a ridge regression standardised on the
  training dates.
- **Cue model**: the baseline plus "category is *i*". Leave one date out.
  Each date gets one vote.

**Clocks.** The tag clocks are offset by tag-on times. We find a pair's
offset from codas that appear on both tags: equal click count of at least 3
and every gap within 2 ms. We take the median within the densest 3 s
window, which needs at least 5 matches.

| Date | Tags | Offset (Y − X, tag seconds) | Matches |
| --- | --- | ---: | ---: |
| 2014-04-29 | 119a/119b | −1870.161 s | 75 |
| 2015-03-19 | 078a/078c | −2466.838 s | 9 |
| 2015-03-31 | 090a/090b | −1449.715 s | 176 |
| 2015-04-01 | 091a/091b | −2000.202 s | 60 |
| 2016-05-12 | 133a/133b | −109.238 s | 9 |
| 2015-03-19 078a/078b and 078b/078c; 2015-04-10 100a/100b; 2014-04-16 106a/106b; 2014-04-24 114a/114b | | no clock | 0–4 |

## Every candidate accounted for

A candidate is one coda credited to a wearer on tag X, paired with each other
tag Y deployed that day. The first applicable reason is counted.

| Count | Status |
| ---: | --- |
| 832 | candidates |
| 304 | excluded: no clock for the pair |
| 129 | excluded: cross-view duplicate in the cue or 30 s history (see below) |
| 47 | excluded: no usable *a*/*i* label or duration mismatch over 1 ms |
| 146 | excluded: B's tag outside its annotated on-animal span. This includes every 133a → 133b case, because 133b has no wearer-credited coda |
| 0 | excluded: sensor gap |
| **206** | **retained** (832 = 206 + 626) |

**Cross-view duplicates.** Tags are on different whales, so a wearer coda
should not appear as a wearer coda on another tag of the same day. We
flagged every wearer (role-1) row that matched a wearer row on another
same-day tag (equal click count, every gap within 2 ms, no time limit).
Both sides of the match were flagged, 109 rows in all. Any case whose cue
or 30 s history touched a flagged row was blocked. That removed **129
candidates**. 85 of them would otherwise have had a usable label.

The 206 retained cases form seven directed pairs: 119b→119a 16,
078a→078c 50, 078c→078a 3, 090a→090b 62, 090b→090a 26, 091a→091b 27 and
091b→091a 22. Runs of cues less than 30 s apart on a pair form **23
exchanges**. The cases inside one exchange are not independent.

## Result by date

Mean B displacement (m, positive = deeper):

| Date | Cases (a / i) | Exchanges | Next 10 s after *a* | after *i* | **Previous** 10 s, *a* | *i* | Saving (m²) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-29 | 16 (10 / 6) | 1 | +1.29 | +0.93 | +1.84 | +1.35 | +0.0053 |
| 2015-03-19 | 53 (18 / 35) | 6 | +0.02 | −0.09 | −0.31 | −0.12 | +0.0142 |
| 2015-03-31 | 88 (49 / 39) | 10 | +6.71 | +0.12 | +6.38 | +0.61 | −0.0614 |
| 2015-04-01 | 49 (33 / 16) | 6 | +11.69 | +6.41 | +11.26 | +5.75 | −0.0483 |
| **Mean by date** | | | | | | | **−0.0226** |

- **Label shuffle.** We permuted the category within date × rhythm type and
  refitted. 403 of 999 shuffles matched or beat the observed saving
  (p = 0.404).
- **Pooled saving.** The pooled saving was −0.0337 m² per case. An exchange
  bootstrap within date gave a 95% interval of [−0.118, +0.045].
- **Future placebo.** We substituted the category of A's next labelled coda
  starting more than 10 s later, which B could not have heard inside the
  window. On 199 cases with such a coda, the placebo saving was +0.0059
  against an observed −0.0152. The real category did no better than a coda
  B had not yet heard.
- **Already underway.** We used the same cue to "predict" B's displacement
  in the 10 s **before** the coda ended. That gave savings on 3 of 4 dates,
  and the fitted sign was the same on every fold. The category was linked to
  movement that had already started.
- **Dominant date.** We dropped 2015-03-31 from training and testing and
  refitted. The remaining three dates then gave +1.91 m² (3/3 positive).
  This is not support. With only two training dates the baseline error on
  2015-03-19 and 2015-04-01 rose from 5.7 and 1.3 m² to 16.1 and 46.9 m².
  The indicator then absorbed date-level differences in descent. With automated labels the same refit gave
  −4.15 m² (2/3).
- **Fitted sign.** The cue coefficient was positive on three folds and
  negative on one. The plan required agreement on every fold before a
  direction could be stated, so no direction is claimed.

**Secondary outcome, |pitch change| over 5 s.** With hand labels the date-mean
saving was +4.35 deg², positive on 3 of 4 dates. Two checks were added after
scoring, outside the plan. A shuffle gave p = 0.048, and a future placebo on
the 199 cases gave +0.03 against +3.50. With automated labels the saving
reversed to −7.38 deg² (1 of 4 dates, post hoc shuffle p = 0.932). By plan
a secondary cannot rescue a failed primary. Its sign also depends on which
labeller is used, so we treat it as a lead for a fresh test, not a finding.

## Examples

- 2015-03-31, S19A row 2449 (090b calling, 090a listening), category *a*.
  The listener went 14.7 m deeper in the next 10 s, but had already gone
  14.4 m deeper in the 10 s before. Typical of the *a* excess on that date.
- 2015-04-01, S19A row 2654 (091a calling, 091b listening), category *i*.
  The listener rose 0.28 m after having descended 0.44 m before. The cue
  model helped only slightly (squared error 0.263 → 0.234).

`--details` lists every case with its S19A row (header = row 1), category,
outcome, previous displacement and both squared errors.

## Limits

- Four dates and 23 exchanges. 2015-04-01 is a [spent date](../../experiments/README.md#which-recordings-count),
  and all of these recordings have been analysed before. This is
  exploratory reuse, not an independent replication.
- Hearing is not established. The tags record the coda, but the whales'
  separation is unknown.
- Labels cover only codas credited to wearers. The 119a hand labels are blank,
  so 2014-04-29 contributes only one direction under hand labels.
- Missing annotation is never treated as silence here. The outcome comes
  from continuous sensor records, and B's tag must lie within its own
  annotated on-animal span.
- Strongest rival: the caller's posture and the shared dive state shape
  both the spectrum and the recipient's movement. The pre-t0 check is
  *consistent with* that rival. It does not identify it as the cause.

## Next decisive test

Find new simultaneously tagged pairs with blind spectral labels on both
wearers and a measured separation. Freeze the forecast at the coda's last
click, as here. Test the pitch-change lead only where both labelling methods
agree, and require that the pre-t0 movement already be in the baseline.

## Changes after the plan

- One sensor file (133b) is sampled at 12.5 Hz. Sample indexes use each
  file's own rate, where the plan assumed 10 Hz. 133a/133b obtained a clock,
  which the plan did not expect. Under the frozen on-animal rule it
  contributes no case.
- The plan did not say which cases the placebo is scored on. It is compared
  with the observed cue on the same 199 cases that have a later labelled coda.
- Added after scoring, display only: the previous-10 s means in the date
  table, the per-pair counts, and the shuffle and placebo for the
  secondary outcome. No threshold, window or feature was changed.

## Independent check

A separate agent wrote [`vowel_move_check.py`](../../experiments/vowel_move_check.py)
from the frozen plan and a list of operational definitions. It never read
the scorer. It reproduced every clock offset, the 109 flagged rows and all
exclusion counts for both labellers (832 = 206 + 626 by hand, 832 = 191 + 641
automated). It also matched the per-pair counts and every per-date baseline
and cue error to six decimals. This checks the calculation on the same
recordings. It is not a replication.

## Reproduce

See [experiments/README.md](../../experiments/README.md#vowel-and-movement).
