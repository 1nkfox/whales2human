# W01 against a missed click: result

@aklto · Claude Opus 5.5 (Claude Code) · [plan](w01-missed-click-plan.md) committed before any statistic was computed · scorer committed before it was run · track [T03](../theories/current/endings.md), parent [W01](../discoveries/closing.md).

**By the frozen rule, a click nobody marked does not account for the W01 matched advantage on the Pacific collection.** The rule was chosen on Dominica and S02 did not choose it, but S02's W01 outcomes were already public, so this is a test of a new rival on reused annotations, not new recordings.

## The rival

If a faint click in a steady train is not marked, the two gaps around it fuse into one gap about twice the pace. With a pace of 30 to 60 ms that is 60 to 120 ms, near the 100 ms trigger. If clicks fade at the end of a call, the trigger could be the first dropout before the rest go unmarked. Then the trigger gap should equal the gap before plus the gap after, and the train should *snap back* to its old pace after it. A real slowdown stays slow.

A forecast is **missed-click consistent** when the next gap `N` is at most 1.25 times the gap before the trigger `B`, and the trigger `T` is within 20% of `B + N`. When no click follows the trigger, only `T` within 20% of `2B` is required, which is generous to the rival.

## What happened on S02

| | Forecasts | Missed-click consistent |
| --- | ---: | ---: |
| Ends at the trigger click (0 left) | 195 | 54 (doubling only) |
| 1 click left | 66 | 0 |
| 2 clicks left | 7 | 0 |
| 3 or more left (misses) | 17 | 2 |
| All | 285 | 56 |

Where a click follows the trigger, the next gap stays long: median `N/B` 1.62, and only 16 of 90 have `N <= 1.25 B`. None of the 73 hits with one or two clicks left has both snap back and a trigger within 20% of the sum of its neighbours. Median `T/B` is 1.40; 66 of 285 triggers lie between 1.6 and 2.4 times the gap before.

| Matched comparison (peers as in `closing.py`) | Matched | Within two | Expected | Advantage per case | Date bootstrap of sum(O − E), 95% |
| --- | ---: | ---: | ---: | ---: | --- |
| All forecasts (reproduces W01) | 129 | 123 | 105.17 | 0.1382 | 4.33 to 39.83 (28 dates) |
| Missed-click consistent removed | 119 | 113 | 95.83 | 0.1443 | 4.00 to 36.33 (25 dates) |

The retained advantage per case is 1.044 times the full one and its interval is above zero, so the frozen verdict is **RIVAL DOES NOT ACCOUNT FOR THE ADVANTAGE**. The ten removed matched forecasts come from 1989-04-20 (1), 1989-05-02 (2), 2000-08-05 (3), 2000-08-07 (1), 2007-05-26 (2) and 2008-06-13 (1).

The [separate recount](w01_missed_click_recount.py), written with pandas and NumPy without importing `closing.py`, reads the click count from `nclicks`, rebuilds eligibility, trigger, peers and the flag, and recomputes the verdict: 354 eligible, 285 forecasts, 268 hits, 56 flagged, 123/129 vs 105.17 and 113/119 vs 95.83, bootstrap of the kept sum [3.33, 37.67] (5,000 draws, its own seed), verdict the same.

## Trying to break it (exploratory, added after the verdict)

These variants were not in the plan.

| Variant | Forecasts removed | Kept matched | Expected | Share of full advantage | Bootstrap 95% |
| --- | ---: | ---: | ---: | ---: | --- |
| Looser: within 30%, snap back `N <= 1.5 B` | 111 | 85/91 | 69.83 | 1.21 | 2.00 to 35.00 (21 dates) |
| One or two missed clicks (`T ≈ 2B + N` or `3B`) | 66 | 108/114 | 92.33 | 0.99 | 1.67 to 35.67 (23 dates) |
| Worst case: any trigger at least 1.6 `B` | 79 | 106/111 | 90.33 | 1.02 | 2.67 to 34.67 (23 dates) |

## Secondary collections (descriptive)

* S03 Galápagos: 13 forecasts, 2 consistent (both ending at the trigger); no matched peers, as before.
* S01 Dominica (development dates, where W01 was chosen): 74 forecasts, 4 consistent, 0 of 63 with one or two clicks left; matched 52/54 vs 32.67, without the 4: 49/51 vs 30.00.

## What this cannot exclude

* It only reads the marked intervals. Clicks that faded *after* the last mark are invisible here, and so is a missed click whose neighbours were also mis-timed.
* The 195 forecasts that end on the trigger click cannot show snap back. For them the rival is tested only by doubling, and removing every doubled one leaves the advantage intact, but whether more faint clicks followed is unknown.
* It does not test the rival the [discovery page](../discoveries/closing.md) names first, consistent rules for cutting a recording into calls, nor a detector that stops at a fixed gap.
* Peers are matched on the same date only; dates are not independent encounters, and the Pacific advantage already concentrates in two clan groups (see W01).
* The dropout tolerance (20%, 1.25) was set without data but not calibrated against known omissions; [T-786](../theories/failed/w01-missed-tenth.md) shows a planted omission at click ten can create false alarms, which is a different question.

## Progress

Stage 1 (Hear), check *settled*, stays at 3 of 4. One named rival is ruled out on annotations of a collection that did not choose the rule, but the cutting-rule rival remains.
