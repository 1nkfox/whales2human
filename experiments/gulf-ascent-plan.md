# Does recent feeding activity elsewhere in the group delay an ascent?

@vezmenov · exploratory · 2026-12-20. I have seen the plots, including
the aligned dives, and summaries from #160, #163, #164 and #170. No
ascent scores or digitized counts yet. A prey patch still attracting
one whale might keep a companion down too. The rival is ordinary ascent
timing, common depth and disturbance. This concerns the *start of a large
rise*, not movement toward A's depth (#163), a shallow return (#53),
buzz incidence (#160), or restarting strokes (#170).

## New encounter and measurement gate

Reserve the whole 11 September 2002 SWSS trio in the Gulf of Mexico,
[Year 1](https://espis.boem.gov/final%20reports/3041.pdf) §5.7,
Figure 5.7.6, PDF page 128, SHA256
d63abe59950191c69c88b3d9500b35614ffcc755d3626155e0e7b362204ed8e3.
Three separate DTAGs, **one** encounter. Use top, middle and bottom
traces on the same axis. Do not assign by synchrony or assume a suffix
order. Read depth from the colored centerline using each axis and the
candidate creak marks from the repeated hollow triangles. No reliable
count under overlapping symbols. No explicit symbol key seen, so check
geometry, hand-read marks independently and compare order of magnitude
to printed creak rates. A missing triangle means no *visible mark*.
Do not claim original click recovery, silence, capture, or reception.
If symbols cannot be recovered, report the gap. Do not join the
separate black bars in [Hildebrand et al. Figure 8](https://www.cetus.ucsd.edu/docs/reports/HildebrandNRDA-July2012.pdf).
At least one bar appears offset from the attachment times in
[Miller et al. Table 1](https://doi.org/10.1016/j.dsr.2009.02.008).
Use that table's shared exposure interval 12:16–14:20 local as context,
including any interruption.

## Freeze the rule

- Train on the four distinct pairs of [#160](https://github.com/DenisSergeevitch/whales2human/pull/160)
  (2019 Norway S160W, 241a/b, 244a/245a, 255b/c and 259a/b). Use
  baseline or exposure mask on **both** tags. Compare withholding each
  entire experiment first, then fit all four once for the Gulf. Never
  tune on Gulf outcomes. A marked buzz start in a minute is the closest
  Norwegian proxy for a plotted creak. Different annotations, region,
  animals, noise and grouping make this a demanding transfer.
- At each minute t on recipient B's clock, forecast a depth reduction
  of ≥150 m by t+4 min. In the Gulf start on integer local minutes.
  B must be ≥300 m at t, ≥200 m at t−1 through t−5, risen ≤40 m in
  the last minute and ≤60 m over two. Do not select on future A.
  Require measured B depth to t+4, and past measurements and labels.
  Use A's latest depth at or before t (lag <1 minute), require ≥200 m
  there and for five minutes back. The cue is any marked A start in
  minutes −5, −4 or −3 relative to that depth, leaving ≥2 minutes
  for propagation and reading error. Measure B's own marks over
  [t−5,t−2) and [t−2,t). Use the same definitions on the plot, reading
  marks by center. Record exclusions. Test all directions and average
  probabilities across eligible donors before scoring a B minute.
- Logistic baseline with intercept and fixed scales (no centering).
  For each whale include current depth / 500, changes over 1, 2 and
  5 minutes / 100, absolute 1-minute change / 100. Add absolute depth
  difference / 200, both B indicators and current B exposure flag.
  Penalize by half the sum of squared slopes, no intercept penalty.
  A recent marked feeding series predicts **lower** odds of ascent.
  Compare adding −0.4 to log odds for marked A only (about a third
  lower odds). No refitting or constant advantage on unmarked rows.
- Score Brier saving averaged equally across recipients per experiment,
  then equally across experiments in Norway. Show mistakes, changes
  by recipient, deletion of each group or Gulf recipient, and removal
  of exposure times. Compare to 999 random circular shifts of the
  A indicator across eligible times for each directed pair (seed 254).
  Also shift plotted marks by ±1 min, test hand-read marks and remove
  any last-minute rise >10 m. These controls stress timing, not common
  causes. No independent-minute inference.
- Require ≥20 positives overall in Norway and ≥10 in the Gulf with
  both cue states there. Require saving ≥.001 in each region, positive
  when any group or recipient is omitted, same sign in sensitivities
  and upper shift tail ≤.05 in each for a lead. Nonpositive saving
  rejects transfer in that sample. Sparse or fragile gains remain
  inconclusive. The Gulf figure alone cannot establish replication.
  Recount from source locators, check target geometry and scoring
  independently and replay from a clean checkout. Preserve failed
  versions. Command will be python3 -I experiments/gulf_ascent.py
  with external table and optional report paths.
