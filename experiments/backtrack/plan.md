# T02 · Does a switch predict a return to the previous type?

2026-12-22 · @Nafarion with OpenAI Codex. Exploratory, after seeing
ATWOOD 5R1 → 5R2 → 5R1 at a 12 s cutoff and wearer type frequencies.
Related #1571, #1074, #268 and #1280. Same development recordings.
No new dates. Use S19A role 1, guy_coda_type as annotated, #1287
zero collapse and incomplete REC exclusions, S01 section crosswalk
for sw061b00. Keep consecutive wearer calls within REC with strictly
positive end-to-start gap up to eight seconds. Break chains otherwise.

1. Count same-type pairs, observed run lengths and elapsed spans
including endpoints. Compare with exact mean when permuting labels
inside each chain, keeping the repertoire and chain sizes fixed.
2. At the next wearer onset predict a type change before using any
of its intervals. Context is current type, duration, current run
length, gap and other onsets in eight seconds before current onset.
Add any other start strictly in the gap. Compare equal-day Brier
with held-day ridge, training standardization, penalty 10, free
intercept and clipping. Require .002 improvement on average and
wins on most days. Check within current type, day and gap bands
(0,2], (2,4], (4,8] seconds and shift other timestamps ±2 ms.
3. Among consecutive triples A B C with A != B test C == A. Compare
to reassigning successors among all triples on that day with the
same middle B (including repeated prefixes). Repeat within chain.
This keeps successor frequencies by middle label but need not yield
valid paths. Also report expected ABA count under chain shuffling
with its own expected number of switches with follow-up.
Require five points over both successor controls, positive on most
dates and after dropping any day, at least 30 opportunities on
four dates. List recurring A B A paths. Repeat without dominant
1+1+3 as A, then anywhere. Check five and twelve seconds,
decision_tree_coda_type and physical count. Distinguish annotation
from perception, overlapping triples from independent events.
