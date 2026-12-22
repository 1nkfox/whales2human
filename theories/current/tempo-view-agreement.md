# Does a second recording reproduce the first-five-click tempo cue?

Owner @hey-dmitri · ChatGPT · [PR #1175](https://github.com/DenisSergeevitch/whales2human/pull/1175). **Conditional annotation agreement, exploratory; no listener claim.** With opening intervals held out of the match, 221 of 225 candidate paired recordings agree within the frozen 5% span tolerance (98.22%; equal-date 99.16%). Zero cross-date candidate links passed the same matching rule. Four disagreements all occur on March 31, 2015, and all have different recorded click counts. Only four of the original 54 #9 forecast opportunities have all five acoustic features/target corroborated by one other recorder; all four are on that same date. This is too little to adjudicate the opposed fitted slopes in #6 and #9.

## Question and frozen rules

[PR #9](https://github.com/DenisSergeevitch/whales2human/pull/9) and merged [#6](https://github.com/DenisSergeevitch/whales2human/pull/6) tested whether the first-five span of another voice improves a forecast of the wearer's next opening. Both lost to wearer persistence on overlapping recordings. The strongest measurement rival is inconsistent placement of the first five marks on the two recordings. We asked whether a paired view reproduces the span without first requiring similar click intervals. Related [#1053](https://github.com/DenisSergeevitch/whales2human/pull/1053) by @ZabelinK established the onset-neighborhood approach and found ornament disagreements on candidate links; [#98](https://github.com/DenisSergeevitch/whales2human/pull/98) by @AlexVolkov31 checked the next start, count and timing after anchors; [#85](https://github.com/DenisSergeevitch/whales2human/pull/85) compared within-click pulse changes. This study measures the particular five-click opening cue used in #9, not ornaments, intra-pulse intervals, or the next annotation after an anchor.

[Frozen public plan](https://github.com/hey-dmitri/whales2human/commit/840f805b4b4f8a954681be19655d8783d361dc41). Same seven previously used S01 development dates; no spent later dates, no train/test fit, no biological replication. For every candidate five-consecutive-start window in the same REC, require gaps >0 and ≤12 s and immediate neighbor gaps >20 ms. Fit a single shift from the four *flanking* onset differences excluding the center; all five differences must be within 10 ms of their four-neighbor median. Keep only reciprocal unique links between a date's fixed primary tag and any alternate tag on that date. Role, click count, span and ICIs do not enter matching. Replay the same procedure against other-date views; the control has no matched encounter by date. This is a conservative context link, not independent evidence that a sound was emitted by a particular animal.

Score valid prefixes (at least five declared clicks, four positive finite gaps) among links with a prefix on at least one side. Valid on only one side = disagreement. Otherwise ratio of longer to shorter first-four-gap sum ≤1.05 = agreement. The frozen reliability screen requires at least 20 denominator pairs on at least two dates each supplying ≥5, cross-date raw match rate ≤10% of same-date rate, equal-date agreement ≥95%, each date with ≥5 pairs ≥90%, and omitting the largest date agreement ≥95% with ≥5 remaining. The tolerance is an engineering check, not a population test or a confidence interval. Credits are counted only after matching.

## Results

3,030 in-scope marked rows, all with finite onset; 2,477 five-row windows, 173 excluded by window timing, 2,304 eligible window centers across views. Counts below are centers in the fixed primary view and alternate views, not animals. No ambiguous matched primary or counterpart centers survived; 225 raw candidates, all reciprocal unique. Cross-date control: 0 candidates among 3,007,159 center comparisons, compared with 225 among 61,280 same-date comparisons. These combinations are not independent trials or probabilities of identity; the decoy checks gross accidental matches.

| Date | Primary centers | Alternate centers | Linked | Both agree | Numerical disagreement | One prefix invalid |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 78 | 47 | 0 | 0 | 0 | 0 |
| 2014-04-24 | 0 | 31 | 0 | 0 | 0 | 0 |
| 2014-04-29 | 65 | 64 | 62 | 62 | 0 | 0 |
| 2015-03-02 | 1080 | 0 | 0 | 0 | 0 | 0 |
| 2015-03-19 | 136 | 30 | 4 | 4 | 0 | 0 |
| 2015-03-26 | 328 | 0 | 0 | 0 | 0 | 0 |
| 2015-03-31 | 234 | 211 | 159 | 155 | 2 | 2 |
| **Total** | **1921** | **383** | **225** | **221** | **2** | **2** |

All links have at least one valid prefix. Pooled agreement 221/225 = 98.22%; equal-date 99.1614%; March 31 alone 155/159 = 97.48%, other two dates 100%. Omitting March 31 gives 66/66 = 100%. Both valid = 223; four of those have unequal declared counts (two numerical disagreements and two within tolerance). Median absolute span discrepancy 0.0999 ms; maximum 190.302 ms. Median/max absolute log ratios 0.000107668 / 0.163907. These are view discrepancies, not true measurement error. **The operational gate passes** on this linked subset; this does not certify unresolved or unlinked calls.

| Local wearer credits | Agree | Disagree |
| --- | ---: | ---: |
| Both tags credit their wearer | 22 | 0 |
| One tag credits its wearer | 87 | 1 |
| Neither tag credits its wearer | 112 | 3 |

The 22 double wearer credits are a warning that equivalent tempo is not equivalent to valid caller attribution. Neither tag's annotations establish the source or direct arrival.

### Explicit counterexamples

CSV row locators include header. Milliseconds below are spans of the four observed gaps; “—” means unavailable due to fewer than five marks.

| Primary/alternate rows | Declared clicks | Prefix spans (ms) | Outcome |
| --- | --- | --- | --- |
| 2121 / 2406 | 5 / 6 | 1258.787 / 1068.485 | >5% discrepancy |
| 2127 / 2412 | 5 / 6 | 1248.109 / 1060.506 | >5% discrepancy |
| 2160 / 2445 | 5 / 4 | 1326.512 / — | Only one prefix |
| 2228 / 2516 | 4 / 5 | — / 1208.546 | Only one prefix |

Post-score explanatory check, not a change to the matching or decision: remove each possible mark from the longer train and align relative click times, select smallest maximum residual. For those four pairs, one deletion (respectively clicks 3/6, 2/6, 4/5, 5/5 of the longer annotation) makes the remaining relative marks match within 0.292, 0.153, 0.327, 0.054 ms respectively (rounding up). This is compatible with one additional or missing click mark, but without the acoustic recordings cannot determine which view is right, whether an extra mark is an actual ornament, overlap, echo, or annotation artifact. All four initial discrepancies remain in the score.

### Direct check of the negative forecast in #9

Reconstructed its 54 eligible opportunities from the exact published scorer, no refit. Only four cues and four targets have onset-only alternate links, all four cue/target pairs have valid prefixes, and the same four opportunities also have all three histories, cue and target connected to the same alternate REC with valid prefixes. On all four, the two views agree on the three-way tempo change classes using the frozen 5% band for A current versus A previous and B target versus B previous. In only one is A slower in both views; in three A is unchanged. For B one is slower, one faster, two unchanged. Coverage: 4/54 (7.41%), all March 31 (4/8 of its cases); none on the other four scored dates. The weaker finding is therefore conditional agreement in linked views, **not an explanation of the slope conflict or a replication of the prediction**. Repeating the wearer's last opening still won in #9.

## Reproduction and credits

[S01](../../SOURCES.md#s01-dominica-dialogues) Sharma et al. (2024), *Contextual and combinatorial structure in sperm whale vocalisations*, Project CETI / Dominica Sperm Whale Project. Original researchers collected and annotated the calls. Reuse dialogues CSV from the pinned release; archive rights for underlying material are handled as in S01, link only. Credit @ZabelinK #1053 for the independent-of-span adjacent-start strategy and @AlexVolkov31 #98 for the paired annotation question; this study uses a new implementation, does not execute their code or open ornament pickle files. The parent scorer is our own code at the immutable reviewed #9 revision. No raw file, audio, private per-view output, or locations redistributed.

```sh
D="$(mktemp -d)"
curl -fsSL 'https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv' -o "$D/dialogues.csv"
curl -fsSL 'https://raw.githubusercontent.com/hey-dmitri/whales2human/1c8cbf7572414a2cfc1a24fed4e7a8c9821276a6/experiments/tempo_forecast.py' -o "$D/parent.py"
python3 -m venv "$D/env"
"$D/env/bin/python" -m pip install numpy==2.3.5
"$D/env/bin/python" -I experiments/tempo_view_agreement.py "$D/dialogues.csv" --parent "$D/parent.py" --details "$D/links.csv" --explain-disagreements
"$D/env/bin/python" -I experiments/tempo_view_agreement_check.py "$D/dialogues.csv" "$D/parent.py" "$D/links.csv"
```

The scorer verifies both SHA-256 digests, indexes by first relative flank and checks median offsets explicitly. The independent Decimal/NumPy implementation compares entire Cartesian onset-difference matrices with a necessary 20 ms range filter, exact Decimal median and prefix ratios; it reproduced all 225 links, all discrepancy classes, zero decoys, and all four fully linked #9 opportunities and class directions. Parent opportunity selection uses the same pinned scorer, which the maintainer previously independently reproduced. Both scripts print per-date counts and the second checks every link. The optional one-mark deletion diagnostic is post-plan and never changes the score.

**Next decisive test:** independent raw paired audio with all early marks blindly re-annotated, independently established caller identities and time/coverage around the recipient's action. Compare the early tempo against the recipient's prior movement/rhythm, then score independently new encounters. No launch discovery or translation progress change.
