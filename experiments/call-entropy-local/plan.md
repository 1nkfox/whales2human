# [NEW] Does S02 next-type order add information beyond local repertoire mix?

Owner: @SeiOkami. First-plan commit; freeze before any transition outcome is scored.

## Question, unit and scope

Does the next *different supplied coda type* in Pacific S02 catalogue order become more predictable when the immediately preceding distinct type is known, beyond a trailing local-repertoire frequency baseline? The rival is local change in which types are being catalogued; it predicts that recent type frequencies explain the next type and that predecessor identity adds no out-of-date predictive value. A positive result describes ordered labels in this table only. It cannot identify callers or receivers, establish acoustic chronology, or imply a biological grammar.

Unit: one transition from a distinct type to the next distinct type inside one ordered S02 stream `(date, clan_name, grpvar, coda_number prefix)`. Order: integer suffix of `coda_number`. Use a transition only when each numeric suffix step from the prior distinct-type row to the target is exactly +1. A gap breaks the run; never bridge an unobserved catalogue number. Simultaneous streams and all views on one date remain one held-out date. No other source or population is included.

The closest result is [T-1805](../../theories/current/call-entropy.md), which used acoustic-cluster letters in whole-day sequences and repeat-removal shuffles; it left local drift and unknown alternation open. The distinguishing observation here is out-of-date prediction of a supplied-label transition after conditioning on a prefix-only, trailing local mix. [#1751](https://github.com/DenisSergeevitch/whales2human/pull/1751) tested directional consistency of type pairs between days, and [#1852](https://github.com/DenisSergeevitch/whales2human/pull/1852) tested reversibility outside S02; neither is this within-stream next-type comparison. This is exploratory reuse of the same S02 table as #1805 and other cited analyses, not independent replication.

## Input and eligibility

Use only S02 Pacific v2 `pacific_coda_data.csv`, SHA-256 `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`. Verify the digest. The staged private copy has this digest. Source credit: Hersh, Gero, Rendell, Cantor, Weilgart and colleagues; source metadata points to OSF v2 and says no separate dataset license was apparent. Publish no source rows.

Require a 10-character `date`, nonmissing `clan_name`, nonmissing supplied `coda_type`, and a `coda_number` with an integer suffix. Preserve `coda_type` as text, including leading zeros. Prefix is all characters before the final digit run. Within stream, sort by suffix; duplicate suffixes make the stream ineligible (structural intake found none). Exclude rows lacking any requirement and do not impute labels. First collapse each uninterrupted, consecutive-suffix run of identical `coda_type` to one distinct-type item. A sequence with a suffix gap starts a new run; transitions across gaps are excluded. A scoreable transition needs 10 prior distinct-type items in the same uninterrupted run plus a target item. This ensures local history is known at prediction time and does not turn annotation absence into a call.

## Frozen forecast and score

Use leave-one-calendar-date-out evaluation. For each held-out date and clan, training is all eligible transitions from other dates only; no labels, rows or streams from the held-out date enter learned transition probabilities. Keep all streams on a date together.

For each eligible target, define `V` using only other-date training labels and the target's 10-item prefix; add one `OTHER` class for any label outside `V`. The target label is never used to define the classes. Baseline `P0` is the Laplace-one frequency distribution of the 10 immediately preceding distinct types over `V ∪ {OTHER}`: `P0(t)=(count(t in prefix)+1)/(10+|V|+1)`. Candidate `Q` is the clan-specific out-of-date predecessor transition distribution with Laplace-one smoothing over the same classes: `Q(t)=(training_count(previous_distinct_type,t)+1)/(training_count(previous_distinct_type,*)+|V|+1)`; if the previous type has no training transitions, use uniform `Q`. Candidate probability is the normalized geometric pool `P1(t) ∝ sqrt(P0(t)*Q(t))`. A held-out target type not in `V` is scored as `OTHER`. Both forecasts use the exact same target and only information available before its catalogue position. Do not fit or tune another parameter.

Primary score is the date-balanced mean reduction in base-2 log loss, `log2(P1(actual)/P0(actual))` bits per scored transition, with transitions averaged within stream, streams averaged within date, and dates equally weighted. Positive is the predicted direction. Bootstrap the 195-or-fewer date units 10,000 times with replacement using NumPy `default_rng(180514)` for a two-sided percentile 95% interval; report the full date distribution and the leave-largest-date-out point gain. Require at least 20 scoreable dates, at least three clans with five scoreable dates apiece, and at least 100 total transitions after all exclusions. A candidate claim requires gain ≥0.01 bits/transition and interval lower bound >0; otherwise report failed if upper bound ≤0, or inconclusive. This is a pre-set practical floor, not evidence of language or meaning.

Report stream/date/clan eligibility and exclusions, all miss counts, per-date gains, and the largest-date omission. Show no discovery or progress-bar advance unless the rule meets its criterion; even then it remains an exploratory association in supplied catalogue order. A computed failure or insufficient support stops the claim. If catalog order's relation to recording time cannot be supported from source metadata, retain only the narrow catalogue-order wording.

## Structural intake and version

Before scoring, confirm digest, field availability, uniqueness of suffixes, counts of eligible streams/dates/clans and adjacent-suffix support. Structural intake on the staged hash found 196 streams over 195 dates and seven clans; 190 streams have at least 20 labeled/orderable rows; 21,874 directly adjacent suffix pairs occur before repeat collapsing; no duplicate suffix stream was found. Suffix gaps occur, hence the explicit run break. These are coverage counts only, not scored outcomes. The table is reused and extensively inspected by prior work; all inferential outputs are exploratory. A separate recording map, caller identities and independent acoustic time are unavailable.

Replay: `python -I experiments/call-entropy-local/run.py PATH_TO_S02_V2.csv`
Independent count and score check: `python -I experiments/call-entropy-local/check.py PATH_TO_S02_V2.csv`

The scorer and check are to be written only after this plan is committed and a real Draft or local clearance is received. Keep derived results, no source rows, and the full dated failure list. No reserved independent holdout is claimed.
