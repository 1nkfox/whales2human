# Does a partner's first gap follow the caller's?

**Negative sensitivity check on reused data.** For the next observed partner call, simply repeating that partner's previous first interval beat a halfway adjustment toward the current caller on every scored date. This is a conditional forecast of the length of one inter-click interval, not a prediction of who will call next.

## Forecast and comparison

At click two of A, A's first gap is known. We asked whether adjusting B's previous gap toward A improves the forecast of B's next first gap. The adjustment was halfway on the log scale (geometric mean). An otherwise identical control adjusted toward A's *previous* gap. Read the [frozen plan](partner-gap-plan.md) in the first commit for the exact comparisons and failure criterion. No thresholds were adjusted after scoring.

We used [Sharma et al.'s S01 dialogue table](../SOURCES.md#s01-dominica-dialogues). The [replay](partner_gap.py) verifies the original file checksum; no source data are redistributed. We fixed one tag per launch development date to avoid counting the same exchange from two receivers. We require A–B–A histories within an exact REC label, no ties and no overlap between the prior complete calls and the next start. The next annotated call of B must start after A's second click and within five seconds. Calls can overlap after the forecast. Source role numbers are local acoustic labels; mistaken attribution, missed clicks and ambiguous group membership are still possible. No independently identified listener or physical hearing time was measured.

## Results

2,442 rows came from the selected tags, 1,398 were on other tags or dates. 206 windows reached the landmark. We scored 138 returns across 31 REC labels on six dates; 45 next calls came from another role than B, 16 were beyond the horizon, and seven were at the end of the recording label (no outcome). These 68 unscored windows are not evidence of silence. The script accounts for all 2,442 rows. Multiple windows within an REC share calls. REC labels are not independent encounters.

| Development date | REC labels with scored returns | Scored returns | B persistence | B with current A | B with older A |
|---|---:|---:|---:|---:|---:|
| 2014-04-16 | 3 | 10 | 0.13139 | 0.37046 | 0.38020 |
| 2014-04-24 | 0 | 0 | – | – | – |
| 2014-04-29 | 2 | 2 | 0.05227 | 0.16141 | 0.19797 |
| 2015-03-02 | 10 | 83 | 0.16850 | 0.25887 | 0.26200 |
| 2015-03-19 | 3 | 15 | 0.11544 | 0.13745 | 0.14467 |
| 2015-03-26 | 8 | 19 | 0.03839 | 0.34441 | 0.34399 |
| 2015-03-31 | 5 | 9 | 0.03132 | 0.12113 | 0.19523 |
| **Equal-weight mean per scored date** | | **138** | **0.08955** | **0.23229** | **0.25401** |

Lower mean absolute log error is better. Current A beat the older-A blend by 0.02172, which in isolation might look useful. But the proposed forecast *lost* to B persistence by 0.14274. Dropping one date at a time, the gain over B persistence ranged from **−0.16688 to −0.11008**; the gain over the older-A blend ranged from **0.01124 to 0.02615**. These ranges measure sensitivity, not confidence intervals. The prespecified requirement to beat both baselines failed. One date supplies 83/138 returns; equal date weights and the sensitivity analysis limit its influence.

**One miss.** S01 data rows 1711–1714 (first data row = 1): A previously opened at 46.25 ms, B at 441.77 ms, then A at 44.72 ms. B's next measured opening was 440.30 ms. Persistence predicted 441.77 ms; blending with A predicted about 140.55 ms. Different pace regimes for the two roles can make pooling worse.

**Interpretation.** This rejects the specified halfway adjustment on these selected returns, not all cross-caller effects. Shared activity or unequal acoustic roles can explain apparent dependence. The weights were not learned; a learned or context-specific predictor would be a *new* hypothesis, requiring new encounters and a fixed split. No re-use of the reserved six later dates. [T02](../theories/current/shared-rhythm.md) asks a distinct question about joint switches and remains open.

## Relationship to other open tests

[PR #5](https://github.com/DenisSergeevitch/whales2human/pull/5) is the closest comparison. It also forecasts a first gap at click two with a five-second horizon, and asks whether a fresh cue beats older context. Its recipient is the wearer, the model averages two past wearer gaps with either the current cue or the most recent nonfocal cue (possibly from a different role), and error is in milliseconds. It also tests May data. [PR #8](https://github.com/DenisSergeevitch/whales2human/pull/8) uses the same endpoint and landmark but tests a quarter-step from a scene-adjusted baseline, with a 0.25–8 s return window for the wearer; six of its seven S01 tags are shared here. Unlike this test, both may admit intervening starts before the return.

The narrow addition here is a **same-local-role time control** in strictly consecutive A–B–A–B starts, without making B the wearer by definition. With equal shifts on the log scale, the current A beat its own previous A on average, but both adjustments lost to repeating B. This verifies sensitivity to a different selection and control; it is not an independent biological replication and does not establish which animal heard the cue. No model or sample settings were changed when these related contributions appeared.

[PR #9](https://github.com/DenisSergeevitch/whales2human/pull/9) uses the same seven development tags, but predicts a five-click span at click five with a fitted history model. [PR #6](https://github.com/DenisSergeevitch/whales2human/pull/6) adds movement covariates and assesses mixtures for that longer span. [PR #12](https://github.com/DenisSergeevitch/whales2human/pull/12) compares a completed coda with a future mirror and scores full-coda duration. Matching the published #12 development manifest by original S01 cue and target row identifiers (with its header counted) finds **21 identical pairs** among its 131 and our 138 returns. A comparison of these scores is not independent evidence.

## Replay

Use Python 3.11+ and the [pinned original S01 CSV](https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv) outside the checkout, as described in the [source ledger](../SOURCES.md#s01-dominica-dialogues). Run:

```sh
python3 -I experiments/partner_gap.py /path/to/sperm-whale-dialogues.csv
python3 -B -m unittest discover -s experiments -p 'test_partner_gap.py'
```

The output includes all exclusions, paired per-date losses, both leave-one-date-out ranges and the largest loss to B persistence. Six synthetic tests check the landmark, censoring, future caller duration, overlap, intervening roles and score arithmetic. An independent calculation from the CSV using log ratios (rather than absolute differences of logs) reproduced 206 forecasts, 138 returns and all three macro errors.
