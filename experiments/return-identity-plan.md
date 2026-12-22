# Is 1+1+3 more frequent when a local voice rejoins an exchange?

@embriodead with Codex. Exploratory T02 follow-up to #446 (audience
size), #189 (reply time), #204 (regional rhythm copying), #1000 (joins).
S24G motivates the label. We cannot infer a greeting or affiliation.
Known before scoring: previous results, annotation counts, nominal dates,
coverage and timing-only availability by tag using reported Duration.
No target-type counts across these pauses inspected. Reused recordings.

At the first marked click of B predict its published S19A guy_coda_type
is 1+1+3 more often after a long interruption. Within one REC and local
Whale stream require previous B onset in (0,60] seconds before t; long
means >=10 s onset to onset. Require a distinct role to have started
after that previous onset and completed by t−0.25 s. Use latest such
completion A. Require previous B completed by t. Reconstruct endpoints
by summing positive stored gaps, reject incomplete histories, onset or
completion ties and missing prior labels. Require an observed target
label for scoring, keeping the other published types together. Count
missing outcomes separately. No inference from unmarked time.

Compare long vs short within REC, B role, previous B identity flag and
A identity flag. This holds recent repetition and immediate copying fixed.
Weight mixed strata by nLong*nShort/n; mean paired binary difference per
date, then equal date weights. Report raw, stratified and unmatched,
counts by role, wins with discordant outcomes, date deletions and exact
whole-date sign flips (symmetric differences assumption, one-sided).
No training or target-driven settings. Require >=30 supported long
returns across >=5 dates, >=2 later dates. Lead requires >=10 percentage
points, upper tail <=.05, positive development and later date means and
all date deletions positive. Retire this directional prediction if with
coverage both panels are nonpositive. Otherwise inconclusive.

Controls fixed before scoring: contrast the preceding B pair (unadjusted
before vs current type change by pause class), rotate outcomes by one
within each REC and B role in onset order, require A role fixed too,
exclude candidates with any other role active at t, omit 061b, limit B
to role 1, split by A flag, and restrict comparison to five-click
targets only as a descriptive count control. Shift all other streams
by ±0.10 s relative to B. Report fragility. Diagnostic forecast: estimate
base probability from OTHER dates for the two binary history flags
(add one success and one miss). Double odds only at long gaps. Score
Brier per date on all long cases, keep short unchanged. No retraining
on later dates: use leave-one-date-out among early, and early only for
later. This is a fixed update, evaluated separately from the association.

Use S19A aab40e2, S01 DominicaCodas.csv 7228c8e for date/clan audit
only (as #446). Verify both hashes. Single views 106a 114b 119a 061b
078a 085a 090a early and 091b 097a 100b 115b 133b 134a previously
scored later. Exclude EC2 sw103a. No duplicate views counted. Other
views only for sensitivity: drop targets with another same-date tag
of equal click count and each gap within 2 ms. Repeated individuals
and units may span days. Tag seconds, within-view only. No sample rate,
drift, direct-path, echo, masking or motion checks available here.
No claim of wearer attachment or hearing. A may not have reached B
and B may already be preparing the call. The estimand is conditional
on an annotated return. Record observed spans, not continuous coverage.
Independent recount of primary pairs required. Run python -I
experiments/return_identity.py ../whales2human-inputs --rows.

## After the primary score

Raw 94/170 vs 642/1031. Conditional difference -7.89 points across
ten dates, early -13.14 and later zero. This retires the directional
prediction as specified. The next-label rotation also went negative.
Do not interpret the opposite direction as a discovery. Check whether
the conditional difference comes from failing to repeat an existing
1+1+3 or from reduced adoption. Split the original strata by previous
B flag. Compare generic exact-type persistence (same guy_coda_type as
previous B), keeping current strata, then fixing previous exact B type.
Count informative dates, leave out the truncated sw061b00 REC, require a
previous B within the same 60 s also before the prior B with identical
previous type (longer run), and inspect contrary locators. Separately
match time since A ended in bands [.25,1), [1,3), [3,10), [10,infinity).
These are exploratory checks on used dates; no additional decision rule.

## Transfer diagnostic after observing reduced repetition

S19A exact type repetition dropped 15.78 points, 17.12 after fixing
the previous exact type. Check a narrower proxy on S04 as a descriptive
transfer. Before scoring the proxy, inspected worksheet format, verified
27 pinned digests, know S04 timing from #204, #359 and social swaps.
Keep the two dates separate, binary 0/1 sheets only, >=2 clicks.
Repeat without the two disputed sheets. Focal is a local annotation,
not a verified animal. All clocks on one sheet. Never combine panels.
Use the same time, exclusion and matching rules. Classify exact fives
as regional-like when min(g1,g2)>max(g3,g4) and g1+g2>=1.4(g3+g4)
(#204 shape). Count repeat of the previous B click count as a proxy for
type persistence. Apply both proxy outcomes also to S19A. No claim of
replication for a different endpoint. Report sparse coverage.

## Last falsification before stopping

Shape changed sign on both May days. Count repetition fell in all
three panels (−12.5, −15.3, −19.1 points). Different previous counts
could cause this. Independently rebuild the proxy cases. Match the
exact previous count as well and then the exact cue count, with
the two pattern flags. Check first scored occurrence per observation
for repeated windows by pairing closest-in-time long and short events
without sharing any of their three rows. Report insufficient support
instead of searching for new cutoffs. No new primary hypothesis.
