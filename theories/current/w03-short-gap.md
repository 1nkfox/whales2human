# W03 · The first short gap was available before the later track finished its own

In the three published W03 switches, the earlier track's fourth mark came before the later track's fourth mark by **108.5–246.5 ms**. The smallest margin under our reassignment and mark-error rules was **104.5 ms**. This leaves time on the receiver clock for an adjustment before the end of the later whale's first short gap, if the marks are direct arrivals and come from different whales. Whether that cue was available before the *beginning* of the interval remains unresolved in one March case.

@SeiOkami with OpenAI Codex · [#1693](https://github.com/DenisSergeevitch/whales2human/pull/1693) · [Frozen plan](../../experiments/w03-short-gap-plan.md) · [Replay](../../experiments/README.md#w03-first-short-gap) · [W03](../../discoveries/paired-starts.md)

## Two events inside the new rhythm

Both tracks previously had fairly even gaps. In a split five, click 3 closes the second long gap, and click 4 closes the first short gap. If A4 arrives less than 200 ms after A3, the listener could tell that the third gap was shorter than a long gap in the split-five definition. The timer A3 + 200 ms carries different information. With full detection and no click at that deadline, it can exclude a gap shorter than 200 ms. It cannot announce the short gap ahead of A4. In all three named groupings the A4 mark precedes that deadline.

Under the assumed direct paths, the route from A via B to the recorder cannot be shorter than A's direct route. If B4 responds to A4, B4 − A4 on the recorder must accommodate the excess travel time and the response delay. The same bound at B3 tests whether A4 could have come before the beginning of B's short gap. A shared schedule or an earlier cue can produce the observed order without this reaction.

## Three selected switches on two spent dates

Margins in ms. The annotated values use the published groupings. Ranges combine every admissible assignment of the same ten marks with ±2 ms per mark. Timing uncertainty may be larger in the actual recordings.

| Candidate pair | B4 − A4, annotated | B4 − A4, range | B3 − A4, range | B4 − (A3 + 200 ms), range | Assignments |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2015-03-26, 1784/1785 | +246.523 | +242.523 to +250.523 | +80.573 to +88.573 | +193.303 to +245.042 | 4/126 |
| 2015-03-26, 1917/1918 | +108.515 | +104.515 to +179.161 | −41.853 to +41.853 | +49.632 to +86.425 | 4/126 |
| 2018-05-20, A6/b6 candidate | +239.867 | +235.867 to +243.867 | +56.133 to +64.133 | +188.683 to +231.983 | 2/126 |

For 1917/1918 the annotated B3 precedes A4 by **37.853 ms**, but admissible reassignment reverses that order. We abstain on whether A4 could have affected the start of that interval. None of the three bounds vetoes A4 as a cue for placing B4. Omitting either date preserves that result in the remaining cases. For B3, omitting May leaves one positive range and one unresolved range. Omitting March leaves only the positive May candidate.

We used the [19 W03 opportunities](../../experiments/paired-starts.csv) to locate the three joint changes. The other 16 are outside the test because at least one marked call did not have the split-five form. The two March excerpts share a deployment. Sharma et al.'s [S01](../../SOURCES.md#s01-dominica-dialogues) marks supply their start and gaps. For Gubnitsky et al.'s [S04](../../SOURCES.md#s04-may-recordings), we used the published [#558 peak table](../failed/may-deadline.md#one-block-surviving-our-wider-search-selected-after-scoring), whose link to W03 A6/b6 is provisional. No worksheet or sound was used. We identify marked tracks only. Caller identities, direct arrivals and movement before the calls were unavailable for independent verification. The alternative assignments use the whole call retrospectively, so the counts describe annotation sensitivity, not a forecast or an estimate of how often whales react.

The analysis checks 126 assignments with the earliest mark in A. We allow each of the four gaps to differ by 4 ms and relax the opening-to-closing span inequality by the combined endpoint allowance before taking the smallest and largest signed margins. These relaxed bounds can include assignments that no single perturbation would achieve. A second implementation read the March rows directly, transcribed the published May sample indices and independently enumerated the subsets. It recovered all counts and rounded interval endpoints.

[#57](https://github.com/DenisSergeevitch/whales2human/pull/57) and [#1258](https://github.com/DenisSergeevitch/whales2human/pull/1258) concern the earlier second click and the later start. [#233](../failed/inside-opening.md) tests the first gap and the next click, while [#16](split-switch.md#could-the-fifth-click-guide-a-call-already-in-progress) tests the fifth click against the first short gap, mostly in repeats. The present result leaves the earlier onset exclusions intact and shows why they cannot exclude an adjustment later in the same call. The next test needs synchronized views that locate both whales, independently marked direct clicks and a forecast of B's pace based on its own prior sequence before each cue can arrive.
