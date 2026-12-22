# T01 · Boundaries from local click spacing

@unomat20b with OpenAI Codex. Exploratory after [the long scan](../theories/current/turns-long.md).
Already known are S19A 892 vs S01 902+903 (#169), the 569 ms gap,
2174/2461, their depth outcomes and prior use of every date. No fresh
test. Freeze before fitting or inspecting new scores.

1. Reconstruct marked arrivals from onset and active intervals in S19A
   and S01 separately. Group by tag, REC and local role, sort by time,
   hide row breaks for segmentation. Break at malformed rows, ties or
   gaps below 2 ms. Inspect other roles inside 892. Compare both March
   31 views. No continuous waveform or identity assumed.
2. Primary tag = most S19A marks per date, alphabetical tie. Omit a
   whole date to infer its cut. Equal-date Gaussian smoothing of log
   gaps 2 ms to 10 s (step .02, bandwidth .18, also .12 and .24).
   Take the deepest intervening minimum between the highest interior
   peaks in 80–400 ms and 0.8–8 s, else abstain. Longer than 10 s
   always splits. Compare >= cut to 500 ms, 1 s and a retrospective
   variant also splitting gaps >=300 ms exceeding twice the median
   of the three preceding and three following gaps together. Report
   stability, eligible edges, agreement with catalogue breaks, splits
   within 15–25 and 19, and surrounding spacing of 892-like gaps.
   Repeat smoothing in S01. Check disputed boundaries via reciprocal
   unique clicks within 0.1 ms per tag, adjacent within respective
   roles. Exclude offset sw133a from linkage. Never pool editions.
3. Secondary prediction at common landmarks. First linked click per
   30 s tag bin on primary tags with both editions and valid S06 as
   in turns_long. Predict next 20 s depth change by ridge 10 with
   depth and preceding 5 and 20 s changes vs adding log(1 + count so
   far) under either catalogue or S19A gap cut. No lookahead for
   count. Fit cut and ridge outside each test date. Equal-date MAE.
   Require >=2% less than movement alone and both catalogues and wins
   over each on a majority of days to motivate a fresh test. Otherwise
   no predictive support. Retrospective linkage and roles, no live
   detection. Check key counts independently. Local exports only.
