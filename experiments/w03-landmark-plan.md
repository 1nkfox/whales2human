# W03 · Does the second onset add information at 250 ms?

Exploratory audit of the published 19 pairs in [W03](../discoveries/paired-starts.md).
I have seen the table, joint labels, first gaps, lag analysis (#778), cutoff
checks (#221, #1019) and the failed broader [timing forecast](../theories/failed/inside-opening.md).
No held-out data or claim of prospective registration.

At 250 ms after A starts on the recorder, does B having started improve
classification of a joint split five over A having no second marked click
yet? Keep W03's retrospective A/B labels and eligibility. Use all 19 pairs
from 19, 26 and 31 March 2015 and 20 May 2018. Pool neither dates nor
microphones as independent trials. No training, new recordings or exclusions.
Stop if the table changes. A and B are local roles. No known listener.

Compare errors for A alone, B onset alone, both conditions together and
always predicting no joint switch. Count corrections and new errors by date.
A long opening is built into the label. It might explain apparent synchrony.
Require fewer errors than A alone and a same-date comparison where A is
still waiting and B's onset status differs, with a higher joint rate for B
already started. Without that contrast, extra information is unresolved.
Count possible joint-label placements among waiting rows before and after
fixing date totals. Check dropping each date and find every common deadline
where the combined rule is error-free. Do not select a new scoring deadline.

## Scoring details added for replay after the local analysis

The audit was run locally before submission. This section documents the
implementation. It changes no score. Use all rows of [paired-starts.csv](paired-starts.csv)
at [6d0c3f9](https://github.com/DenisSergeevitch/whales2human/blob/6d0c3f90566582f755696ef01762554cc5de6648/experiments/paired-starts.csv).
The input is the published selection, even where a later reconstruction
([#1258](https://github.com/DenisSergeevitch/whales2human/pull/1258)) finds another eligible pair.

Use milliseconds on each recorder relative to A's first mark. No offsets,
rounding, external clock or new call selection. Set B1 = `lag_ms` and
A2 = `lag_ms - margin_ms`. At t = 250, count a mark at t as arrived.
Compare false, A2 > t, B1 ≤ t and their conjunction (B1 ≤ t < A2) against
`both_split == 1` for the two completed calls. Each mismatch costs one.
The first gap contributes to the outcome definition. The gap for a pending
click is reconstructed only to determine whether it has arrived by t.

Group by the supplied date, even across recordings. Among waiting rows,
count ways to assign k joint labels to n rows as n choose k, then multiply
the analogous counts for each date. Include empty groups as one arrangement.
For the deadline check intersect [B1, A2) across joint rows and remove
the union of these intervals for non-joint rows. Treat reversed intervals
as empty. This is a sensitivity check on the same labels.
