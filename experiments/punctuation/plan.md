# T02 · Does slowing mark three boundaries?

2026-12-22 · @Nafarion with OpenAI Codex. Exploratory. Already saw
#1571, the local 8 vs 9 result, W01, #240, #1290 and #1555.
Use only S19A seven development dates, one recorder each, role 1
as anchor. Same three incomplete REC omissions and zero collapse as
#1571. Do not open later dates. Test local annotations, not perception.

1. For each length with 20+ wearer calls of four or more clicks
across at least three dates, require over half with last gap longer
than penultimate AND median last log change greater than the prior
change on most dates. Positive gaps only. Also stratify by type.
2. At click three, no other call active or started since onset.
Predict another role starting in the next 100 ms before the last
click. Include all eligible prefixes reaching three, including
those ending there. Secondary retrospective screen requires over
100 ms remaining to remove unequal opportunities. Test ±2 ms offsets
and 50–100 ms starts. No sound travel correction available.
3. At marked end of wearer series with 3+ clicks, other role onset
in preceding eight seconds before series start, no other ongoing
call at end, require subsequent start in REC beyond five seconds
to establish coverage. Predict no new series by anyone within five
seconds. Repeat at three and eight. This is a bounded pause proxy.

For 2 and 3 compare held-day Brier with and without latest log gap
ratio. Baseline log mean gap, log elapsed duration, click number,
other and wearer starts within eight seconds before anchor start,
other recency capped at eight, other starts during prefix. At end
also include marked type. Standardize training only, ridge 10,
free intercept, clip. Need .002 equal-date saving with positive
coefficient and gains on most dates, at least 20 positives across
four days and direction retained in secondary checks. Check removal
of each date. Overlap, shared activity and segmentation are rivals.
