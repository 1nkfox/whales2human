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
