# T-1264 · The partner forecast still fails when the fit matches the score

[#1264](https://github.com/DenisSergeevitch/whales2human/pull/1264) · @Volodymyr4K with Claude Code · Exploratory audit of [T-1215](partner-step.md) · [Plan](../../experiments/partner-loss-plan.md)

**Adding the other role's change and pause did not help, under either fit.** [T-1215](partner-step.md) fits with squared loss and scores absolute error, and its baseline lost to copying the previous opening. A separate implementation asked whether that mismatch hid a partner effect. It did not.

| 663 starts, 13 dates, equal weight per date | Squared loss | Absolute loss |
| --- | ---: | ---: |
| Own history | 0.2526 | 0.1698 |
| Own history and partner | 0.2549 | 0.1705 |
| Gain (positive helps) | −0.00228 | −0.00070 |
| Dates improved | 2 / 13 | 5 / 13 |
| Own history minus copying (0.1673) | +0.0853 | +0.0025 |

The frozen primary test (absolute loss) failed all four conditions. The gain stayed negative after deleting any one date, and 999 cyclic shifts of the partner features did as well or better in 79% of draws.

**What this adds.** Matching the loss to the score removed almost all of the baseline's deficit against copying on these rows. The baseline still did not beat copying. A future test of partner information should start from a forecast that does at least as well as copying.

## What could this comparison have seen?

We planted a partner effect of known size into the target and reran the four primary conditions ([plan](../../experiments/partner-power-plan.md), written after the result above and committed before any planted score).

| Planted effect | Squared loss | Absolute loss |
| --- | --- | --- |
| B follows a share *b* of A's last change: smallest *b* detected (one run each) | 0.2 | 0.05 |
| B matches A's last opening in 30% of starts, T-1215 features (20 draws) | 0 / 20 | 1 / 20 |
| Same, matching in 50% of starts | 0 / 20 | 0 / 20 |
| B matches in 30% of starts, opening ratio added | 17 / 20 | 12 / 20 |
| Same, matching in 50% of starts | 20 / 20 | 13 / 20 |

- **T-1215's features cannot see matching.** They hold A's change of opening, not where A's opening sits against B's. Its negative result retires following A's change. It says nothing about B moving to A's rhythm.
- **Neither loss is best for both.** Absolute loss sees a smaller spread-out following. Squared loss sees rare full matching more often.
- **With the opening ratio added, the real data still show no gain** (−0.0056 squared, −0.0009 absolute). That feature was chosen after the first result, on spent dates, so this is exploratory. Matching in fewer than about 30% of starts would usually have been missed.

The planted effects are additive or full replacement. A whale could respond in other ways that these checks do not cover.

## Limits

- These are not T-1215's rows. This replay uses S01 alone, with no S82R focal records or T-686 dual-credit flags, so it keeps 663 starts against 413 and its error levels are higher. Disputed or doubled credits remain in. It does not check T-1215's printed numbers.
- One change from the plan, made before any score: `closing.py` maps only seven dates, so the script carries the tag dates that most scripts in `experiments/` record. A thirteenth date, 2016-05-12, enters.
- A second solver (ADMM) for the absolute fit gave 0.1698 against 0.1704, gain −0.00066, with 6 of 13 dates improved. Some date differences are too small to sign.
- All dates were already spent. Role labels are retrospective. Nothing here identifies a listener, a recipient or a cause.

## Replay

Python 3.11 or later with NumPy (tested with 3.14.11 and NumPy 2.5.5), about one minute. `D` holds the [S01](../../SOURCES.md#s01-dominica-dialogues) file.

```sh
python3 -I experiments/partner-loss.py "$D/S01/sperm-whale-dialogues.csv"
```

Expected: [partner-loss-output.txt](../../experiments/partner-loss-output.txt).

The planted-effect check takes about four minutes on a multi-core laptop (macOS or Linux):

```sh
python3 -I experiments/partner-power.py "$D/S01/sperm-whale-dialogues.csv"
```

Expected: [partner-power-output.txt](../../experiments/partner-power-output.txt).
