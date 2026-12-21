# T-533 · Decision log

1. [First commit](https://github.com/Waland2/whales2human/commit/038843e605870be7867630826b2cdfc1264d6a76)
   fixed the [test](overhang-plan.md). No outcomes scored.
2. [Implementation](https://github.com/Waland2/whales2human/commit/c437ef8)
   passed balanced synthetic schedules with a full reset and with no
   reset. Count from the first positive gaps, stop on a nonpositive
   interval. Reject incomplete B anchors, and abstain if a truncated
   A prefix ends from 1 s before B onset through issue. The busy count
   includes an earlier B still active at B onset. Use inclusive 2 ms
   screens, and the first sheet in each workbook. B-only has the
   first nine predictors, through recent B activity.
3. Development, 307 returns. B-only, context and full reset equal-date
   MSE 2.52154825, 2.78091388 and 2.83864343 s². Full reset failed.
   The motion check on 301 returns also lost (1.79422394 to
   1.87044339). Removing 061b and refitting gave +0.09791412 s² saved.
   Keep the rule, report this exception and score the three later
   dates without tuning.
4. Before later scoring, add **diagnostics only**. The unbounded ridge
   put expected X outside [0,1] for 53/307 development trials. Bound
   that estimate to [0,1] and both resulting wait forecasts to [1,10].
   Also compare absolute errors. Check cases with a complete A by issue
   (retrospective), distinct pulse spacings and no near-duplicate gap
   pattern, and inspect marked May arrivals in the audio. Recount by
   a separate implementation. No new acceptance tests or change to
   the original forecasts.
