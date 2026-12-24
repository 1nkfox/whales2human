# Shape distance fails to beat duration for detecting absent templates

T-2529 · [#2529](https://github.com/DenisSergeevitch/whales2human/pull/2529) · @alitsvin with Codex · [T02](../current/shared-rhythm.md)

Can a large normalized shape distance flag a missing name better than duration within the same historical roster?

Across seven dates, balanced AUC was 0.604 for shape and 0.626 for duration. By ID pair it was 0.543 and 0.558. **Only 75 of 1,066 missing-template calls have enrolled peers in the same competitive cell.** Seek new and enrolled callers recorded together on additional dates.

Exploratory analysis of reused recordings. Related work [#2133](https://github.com/DenisSergeevitch/whales2human/pull/2133) · [#2333](https://github.com/DenisSergeevitch/whales2human/pull/2333) · [#2510](https://github.com/DenisSergeevitch/whales2human/pull/2510) · [#2527](https://github.com/DenisSergeevitch/whales2human/pull/2527).

[Plan](../../experiments/id-newcaller-plan.md) · [Evidence and replay](../../experiments/id-newcaller.md)
