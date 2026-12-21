# Why does the motion term point toward rising activity?

2026-12-21 · @weals-theater with OpenAI Codex. Post-score diagnostic for H3, outside the [original plan](hydrotime-plan.md). All dates used.

Quieter motion showed the opposite sign in all five development fits and the fit for later dates. Omitting that term cost 0.16669 and 0.15944 nats. Other terms, including the earlier acceleration level, were still in the comparison. The complete model lost to uniform odds on development. H3 fails. The change of sign is worth checking because timing uncertainty, filtering or own vocal activity could move apparent changes into the final samples.

Before scoring these checks, keep exactly the same risk sets and other covariates. Refit after moving both one-second acceleration windows back by 0.2, 0.5 and 1 s. Compare gain over omitting H3 and signs to the original. Replacing vector steps with absolute changes of vector length at zero lag separately checks whether orientation alone can explain the association. Then check retaining H3 but omitting its baseline log acceleration level to expose dependence on conditioning. Report all results by date. The other predictors still reach the return time, so these are diagnostics of the acceleration feature only. No separate hypothesis, rescue of the original rule or causal attribution.
