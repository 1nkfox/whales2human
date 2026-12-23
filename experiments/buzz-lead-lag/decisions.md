# Dated additions before scoring — 2026-12-23

The coordinator verified Draft [#1914](https://github.com/DenisSergeevitch/whales2human/pull/1914), parent track T01. The original plan remains unchanged. Confirmed the external S160W input SHA-256 `aba021b76f73f759ac98bc435e85faaca4320812a3526502917365b6cbdbd7b8` both before and after copying it to private storage. Actual available environment is Python 3.11.9, `rdata==1.0.0`, `numpy==1.26.4`, `pandas==2.2.3` (not the versions proposed in the plan); use this available environment and record it in the replay/PR.

Interpretation choices fixed before scoring:

- Matching unit is a case/control pair of anchor windows within one ordered donor A–receiver B direction and one continuous two-tag baseline run. Each anchor is the five exact consecutive minute rows `t−3..t+1`; the outcomes are B's binary start flags at `t−1` and `t+1`. No minute, direction or anchor is treated as an independent animal.
- A direction with zero accepted matches is reported as empty, never assigned a zero effect. Its deployment's directional average uses only nonempty directions. A deployment is supported only with at least 10 accepted pairs total. Fewer than three supported deployments is inconclusive; the planned score rule otherwise stands.
- Exact sign-flip diagnostic uses only supported deployment means and enumerates all `2^G` signs, two-sided by absolute mean. Do not interpret it inferentially; with G=4 minimum resolution is 2/16=.125; with G=3 it is 2/8=.25. Fewer than three groups has no decision-level sign-flip result.
- No matches are created across an empty direction or across deployments. If several case/control edges tie on all specified values, use original source row order and then tag ID. Matching scores and eligibility remain based only on fields through `t−2`.

No outcome has yet been calculated for the frozen rule. Proceeding is authorized by the verified Draft #1914.