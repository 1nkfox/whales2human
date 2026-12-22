# Decision record

1. [Plan](plan.md), commit `5e9d669` on `13862c7`, after reviewing prior
   work and verifying both inputs, before scoring. A local branch was used
   because GitHub fork creation was unavailable. No unexamined encounters.
2. [Scorer](score.py), `45a79e1`. No changes to the rule. Of 2,871 common
   minutes, 2,332 had a stable flag. C loss .460379 fell to .459561.
   Saving .000817 fell short of .001 and was −.000040 without 259.
   All 81 clock settings improved on C, none met the minimum.
   [Independent check](check.py) agreed on all 8,613 rows. Retire this
   rule. No further tuning on these outcomes.
3. **Descriptive check planned after seeing the results.** The earlier
   comparison used B's last complete minute before the nominal A minute.
   A second candidate can start earlier. For each B target, go back to
   the last complete B minute ending by the earliest possible start of
   *either* candidate under any offset in the range. Use the earlier
   candidate's nominal start minus 15 s as a conservative bound, even if
   that combination would never be selected. Retain the same cases and
   frozen forecasts. Tabulate B before and after by pair and stable flag,
   including both directions. Check if the pooled difference in activity
   was already present before either candidate. This is a measurement
   check, with no new hypothesis, threshold or change in verdict.
4. B was already more active by 14.24 percentage points before either
   possible minute, compared with 13.70 in the target. Each pair kept
   its own contrast sign. All 27 original columns of all 8,613 records
   were unchanged by adding this earlier observation and simplifying
   the future-mark check. To show the cost of the gate, also summarize
   the existing unconditional comparator across the same 81 clocks.
   This extra summary is descriptive and cannot rescue a failed rule.
