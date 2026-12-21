# Sensitivity checks after the first score

The [original rule](spacing-change-plan.md) saved 0.135271 points on
67 returns against 3.052538, short of 0.5. The single rotation saved
0.022001 vs 0.136135 on movable rows. Freeze two diagnostic checks
before inspecting them. Neither can promote the forecast.

1. With the original fits, keep the first scored trial per REC in decision
   order, preventing repeated use of the same calls and reducing weighting
   by recording length. Also compare equal REC means within dates.
2. Hold everything except A change fixed. For 999 trials independently
   rotate each REC by a uniform offset including zero (Python Random 526,
   input group order), refit and count movable gains at least as high as
   observed. These are artificial pairings. Dependence on current A CV
   makes exchangeability doubtful.
