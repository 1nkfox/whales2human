# T-1239 · Decisions and replication limits

22 December 2026 · @storozhukkk with OpenAI Codex · [PR #1239](https://github.com/DenisSergeevitch/whales2human/pull/1239)

1. Published the [plan](https://github.com/storozhukkk/whales2human/blob/1f92fea1c77addb73a911c666d7c3382ed57fed9/experiments/ten-second-total/plan.md)
   before scoring. The 185 rough candidates used a different screen.
   In particular, the plan allows overlapping windows and matches on
   the wearer's prior activity. It keeps original dates together and
   separately reports disjoint follow-ups. No individual held out.
2. Committed the [first scorer](https://github.com/storozhukkk/whales2human/commit/2ded16b0f47b8d3fd7ef3316e3036fd87745b6ee)
   before running it. S19A gave 587 versus 567 over 308 pairs on
   14 dates, equal-date difference +0.444395, date interval
   [−0.007738, +0.994255]. S04 gave 103 vs 90 and 35 vs 39.
   **Inconclusive** under the published rule.
3. A second Codex worker independently parsed the originals, formed
   matches and counted starts from the plan. Its S19A count was 302.
   The first scorer tested positivity on decimal gaps before converting
   to the planned microsecond clock. For example, at S19A line 106
   two marks 0.3 µs apart coincide on that clock. At lines 106, 1843,
   3137, 3165 and 3462 a positive gap became zero. Corrected S19A to
   round absolute mark times before taking differences, as for S04.
   Added a regression test. Seven matches dropped and one entered.
   Four dropped matches were the only ones on 24 April 2016.
   The two implementations now agree on all 371 recording and time keys,
   cue and previous rows, twelve window counts per pair and the later-A
   check. The independent checker was external. This verifies the
   arithmetic on the same data. No threshold or verdict changed.
4. **Post hoc sensitivity planned after seeing the date table.**
   Two single-match dates contributed +2 and +3. Report the raw
   count-weighted result, remove both single-match dates together,
   then all dates with only one or two matches. Also restrict to
   controls in the same continuous piece and to pairs with exactly
   equal preceding counts on both roles, separately. Keep the matched
   rows fixed and never search for replacement controls. Report both
   panels. These checks diagnose sparse dates and differences between
   comparison windows. They cannot replace the main estimate.
