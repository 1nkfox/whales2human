# T-1307 · Decision record

**2026-12-22, before scoring.** [Plan 7325cabd9](plan.md).
[Freeze 27ad6b59e](https://github.com/SeiOkami/whales2human/commit/27ad6b59eedfc984bf502c9e91b4d16f255fbf18).
Use the published angles in radians, one-second steps at floored ticks,
a closed competing-mark interval, all earlier marked starts by role,
and the #688 train-only ridge. The clock sensitivities move sensor
windows only. The backward control also moves the activity history.
Role inconsistencies are fatal input errors in the shared reader.

**Development scored, later forecasts not yet computed.** All seven
dates had support. Across 575 openings, H scored .692645609 and adding
imbalance scored .693878803 (−.17804% saved vs +1% required). Slope
−.005762 per training SD, rotation tail .806, backward +.32191%.
Dropping 061b changed the sign. The reconstruction agreed on all
575 cases within 1.3e−11. Retire the forecast. Keep code and thresholds
fixed to measure the planned later comparison anyway. No tuning.
