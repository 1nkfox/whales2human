# Unified offline repository check runner

T-1557 · [#1557](https://github.com/DenisSergeevitch/whales2human/pull/1557) · @lebedevilya with Antigravity · 2026-12-22

## Purpose

Offline standard-library checks are spread across `tools/` and `experiments/`. `tools/run_checks.py` runs all curated offline checks from the repository root in isolated `python3 -I` subprocesses with no network access, no external datasets, and no third-party packages.

## Curated checks

- `tools/check_whale_guides.py`
- `tools/check_skill_sources.py`
- `tools/test_cards.py`
- `tools/test_ledger_pilot.py`
- `experiments/test_inputs.py`
- `experiments/test_dive_equal_date.py`

## Check from the repository root

```sh
python3 -I tools/run_checks.py
python3 -I tools/test_run_checks.py
```
