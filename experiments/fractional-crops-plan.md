# T-126 · Did the one-second grid miss usable clocks?

@weals-theater with OpenAI Codex. Exploratory follow-up to
[#126](../theories/current/coda-sonar.md). We know all twelve integer
results, the 20 s crop on 225 and the subsequent
[#582](https://github.com/DenisSergeevitch/whales2human/pull/582)
check on 225. No fractional search, cross-file scores or planted tests
seen. #220 uses a different clip. Keep the original forecast retired.

If two releases include the same clicks with a fractional crop, times
aligned on one subset should also locate conspicuous peaks on the other.
Disjoint cuts, sparse or noisy picks, and a long search through ordinary
click trains could instead yield convincing fits on the first subset alone.
This is an offline measurement check. No caller or recipient is assigned.
There is no behavioral target, prediction time or response horizon.
An unsupported clock blocks such a test. Even a pass can match the same
pulse twice or pick echoes. It cannot establish audibility or silence.

## One frozen search

Use all twelve [S62R](../SOURCES.md#s62r-remote-codas) WAVs and
[S120](../SOURCES.md#s120-dominica-pulse-intervals) first-click TOAs
(SHA-256 as in [#126](coda_sonar.py) and its [manifest](coda-sonar.sha256)).
All eight March 2023 dates spent. Keep #126's March 1–4 and 7–15
groups visible. Fit no shared parameters. Within a pair only, use even
source seconds for alignment and odd for a check. These halves share
recording conditions and the search can touch the same sound elsewhere.
No independent confirmation split.

1. Reproduce #126 on the integer grid. Repeat at **every nonnegative
   millisecond** through the last mark. Subtract the trial crop from
   TOAs rounded to ns. Keep a mark if at least 252 ms from the start and
   strictly over 252 ms from the end. Require at least ten marks of each
   parity, fixed on the source clock, using times only for eligibility.
2. As in #126, use absolute causal order-four Butterworth 2–20 kHz
   filtered samples at 96 kHz. A win requires the peak within ±192
   samples of the nearest sample to exceed all ten peaks at ±50, 100,
   150, 200 and 250 ms with the same radius. Tied maxima earn no win.
   Choose the earliest maximum of (even wins − n/11)/sqrt(n), n the
   even count. Lock that choice before using odd heights. Print the
   range and number of maximizing offsets.
3. A pass needs half the marks winning or more on **each** side and
   more odd center wins than any single odd rival. Abstain if no eligible
   crop. Also count all grid points meeting the half-win requirements
   using both halves, then how many also beat the odd rival. This
   deliberately answer-aware ceiling can rule out recovery even with
   perfect selection. Never use it to choose a replacement alignment.
4. Run the identical search on all 132 wrong names, flag shared dates.
   For each selected pass also drop odd marks if any of their eleven
   windows touch any eligible even window (inclusive sample endpoints).
   Require ≥10 remaining, at least half wins and a strict odd lead again.
   Count distinct peak samples and source seconds. Report location ties
   spanning >4 ms as ambiguous. Compare each pass to the decoys sharing
   either file. Keep all cell counts, including unsupported cells.

## Decision and checks

Primary count among eleven previously unsupported names. Predict at
least one new selected pass with a crop over 2 ms from the nearest whole
second, surviving the overlap and tie checks, and no selected pass in
any wrong pairing involving either file. Require recovery of 225 within
2 ms of 20 s with the original pass criteria. Zero new qualifying pairs
with a working control fails this recovery prediction. Ambiguous matches
or missing support cannot establish different recordings. Report counts
by date, ranges on deleting each date, the strongest failed fit and all
false leads. No click-level significance or individual file discoveries
from these dependent searches.

As a sensitivity check, make artificial lists from **all** S62R XLS
click times plus 31.371 s per clip, using parity after addition. Count
ordinary selected passes within 2 ms of the planted shift. Keep these
lists separate from fitting to S120. They check time recovery on marked
codas only. No changes to the rule after the controls. An unsuccessful
search cannot exclude other crops, finer offsets, cuts or clock drift.

Run `python3 -I experiments/fractional_crops.py "$D" --details` with
[#126 inputs](README.md#coda-and-first-click-clocks). Print coverage,
fit, check, best rival, ceiling and individual missed and winning marks
for matched names. Independently recompute key counts from the files.
