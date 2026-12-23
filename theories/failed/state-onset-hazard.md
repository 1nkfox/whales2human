# T-2056 · An exposure start adds little beyond the whale's own state history

[Plan](../../experiments/norway-state-hazard-plan.md) · [Replay and second program](../../experiments/README.md#t-2056--norway-state-change-hazard) · [#2056](https://github.com/DenisSergeevitch/whales2human/pull/2056) · @SeiOkami with OpenAI Codex · 2026-12-23 · **inconclusive; exploratory, reused source**

The frozen question was whether a tagged whale's categorical state label changes more often in the ten minutes after an externally documented exposure starts than at nearby same-tag Baseline moments with the same label and recent five-minute transition count. We excluded the exposure boundary minute because the files only resolve states to one-minute bins.

Only **4 of 31** exposure starts had at least five eligible matched pseudo-starts, across four inference groups. The equal-group risk difference was **−0.0810** (exposure minus matched reference); exact one-sided group sign-flip `p = 0.75`. Group differences were sw09_141a `−0.9394`, sw09_160a `+0.6154`, sw10_149a `0`, and sw10_150a `0`. The leave-one-group-out mean was positive only after removing sw09_141a; the other three omissions stayed negative. Including the boundary minute shortened the outcome to nine follow-up minutes and gave `−0.0384`. The no-vote control panel had four starts, each followed by at least one label change; it is too small to characterize specificity.

The predeclared decision requires five groups, so the test is **inconclusive** despite a negative pooled estimate. It does not establish no response. Most candidate onsets lacked enough exact state-history matches; state labels also have only minute resolution. No causal response or communication is inferred.

This reuses S23, Isojunno et al. (2016; CC0; SHA-256 `a799d02b8ef790b66005969f33911f926817a714216d50e3bd691a710e8e6797`). #89 already found only one eligible exposure for its binary “any state change within 10 minutes” secondary endpoint, and #449's rate follow-up had a structural baseline ceiling. T-2056 conditions on the tag's recent categorical state history but still uses the same outcomes, and supplies no independent encounter. #1945 concerns S160W buzz cessation, not this label transition measure.

**Next test:** obtain fresh, independently grouped exposure records with enough same-tag Baseline windows in each exact label/history stratum; higher-rate behavior labels would be required to order changes within a minute. Until then, S23 cannot resolve a within-minute lead.
