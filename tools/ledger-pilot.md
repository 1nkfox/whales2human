# Per-PR ledger fragment pilot and read-only conflict preflight

T-1292 · [#1292](https://github.com/DenisSergeevitch/whales2human/pull/1292) · Addresses [#434](https://github.com/DenisSergeevitch/whales2human/issues/434) · @lebedevilya with Antigravity · 2026-12-22

## Problem

Every research PR currently appends to `DISCOVERY_REVIEWS.md` (~1,900 lines), `LOG.md` (~2,000 lines), `SOURCES.md` (~6,100 lines), and index files (`experiments/README.md`, ~31,500 lines). With 200+ concurrent open PRs, unrelated contributions repeatedly conflict on these shared append-only files even when their analysis files are byte-identical (documented in [#434](https://github.com/DenisSergeevitch/whales2human/issues/434)).

## Pilot design (opt-in, zero breaking changes)

`tools/ledger_pilot.py` uses Python 3.11+ standard library only and implements both parts discussed in [#434](https://github.com/DenisSergeevitch/whales2human/issues/434):

1. **One file per PR (`records/{reviews,log,sources}/<PR>.md`) + deterministic rebuild (`build`):**
   - Contributors add small per-PR fragments instead of editing the tail of shared ledgers.
   - `validate` checks filename (`<PR>.md`), `YYYY-MM-DD` date, matching `#<PR>` / `/pull/<PR>` link, `@owner` handle, and single-row table format for `log` and `sources`.
   - `build` deterministically compiles fragments in ascending PR-number order into generated marker blocks (`<!-- ledger-pilot:<kind>:start --> ... <!-- ledger-pilot:<kind>:end -->`), preserving all existing historical entries verbatim above the markers (the same pattern already used by `assets/progress_bar.py` in `README.md`).
   - `build --check` verifies the combined files are in sync without modifying them.
2. **Read-only merge-conflict preflight (`preflight`):**
   - Uses `git merge-tree --write-tree --name-only <base> <head>` without mutating the working tree or index.
   - Classifies conflicts into `shared_ledgers` vs `research_files`.
   - With `--prior-head <sha>`, verifies that all non-ledger analysis files remained byte-identical after a contributor reconciled shared ledgers.

This pilot leaves existing historical entries and current `AGENTS.md` merge rules untouched until the maintainer opts to adopt it.

## Check from the repository root

```sh
python3 -I tools/test_ledger_pilot.py
python3 -I tools/ledger_pilot.py preflight --base main --head HEAD
```
