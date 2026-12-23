# Read-only prior-work and clone scanner (`prior_work_scan.py` + optional `fastscan`)

T-1874 · [#1874](https://github.com/DenisSergeevitch/whales2human/pull/1874) · @crimeacs · 2026-12-23

## Purpose

This repository now holds over `1,500` theory and discovery pages (`discoveries/`, `theories/current/`, `theories/failed/`) and over `4,200` files in `experiments/`. [`README.md`](../README.md) and [`.agents/skills/autoresearch/SKILL.md`](../.agents/skills/autoresearch/SKILL.md) ask contributors to name the closest prior result and avoid duplicating completed or failed tests before opening a draft PR.

`tools/prior_work_scan.py` is a read-only, Python standard-library helper that:
1. **Finds the closest prior studies (`--query`)** across `discoveries/`, `theories/current/`, and `theories/failed/` from a draft file or free-text question.
2. **Exports the theory corpus (`--export-jsonl`)** for sub-second fuzzy deduplication / cross-checking with optional [`crimeacs/fastscan`](https://github.com/crimeacs/fastscan) (Apache-2.0, zero-dependency Rust).
3. **Checks for near-duplicate experiment scripts (`--clones`)** against `experiments/`, delegating to `fastscan clones` when installed (catching Type-1/2/3 AI-edited clones across `844k` LOC in `< 0.5 s`) and falling back to a stdlib 5-line shingle check when `fastscan` is absent.

## Measured repo-wide `fastscan` baseline on `4b43d1f54` (informational)

On `origin/main` (`4b43d1f54`, Apple Silicon):
- `fastscan clones experiments/ --min-lines 20 --min-tokens 80 -s 0.85`: scanned `4,292` files (`844,736` lines, `438,825` windows) in **`468 ms`**, surfacing `979` high-similarity clone pairs (`54,059` duplicated lines, `6.4%`), mostly shared boilerplate across related follow-up scripts.
- `fastscan dedup` on all `1,583` `discoveries/` + `theories/` pages (`--threshold 0.45 --verify`): scanned in **`16.7 ms`**, surfacing `21` near-duplicate pairs (`11` closely templated `theories/failed/` pages).

## Usage from the repository root

```sh
# 1. Offline unit tests (stdlib only, no external dependencies):
python3 -I tools/test_prior_work_scan.py

# 2. Find the closest existing studies before opening a draft PR:
python3 -I tools/prior_work_scan.py --query "coda tempo matching within 5 seconds" --top 8
python3 -I tools/prior_work_scan.py --query path/to/my-draft.md --top 8

# 3. Check a new experiment script against experiments/ (uses fastscan if on PATH, else stdlib fallback):
python3 -I tools/prior_work_scan.py --clones experiments/my_new_script.py --against experiments/

# 4. Optional fastscan corpus cross-check (requires https://github.com/crimeacs/fastscan):
python3 -I tools/prior_work_scan.py --export-jsonl /tmp/w2h_corpus.jsonl
fastscan dedup /tmp/my_draft.jsonl --against /tmp/w2h_corpus.jsonl --column text --threshold 0.35 --verify
```

## Limits

Text and code similarity is a **lead-finder, not a scientific verdict**. Two pages can share boilerplate while testing genuinely independent encounters, and two different phrasings can test the same hypothesis. Always read the surfaced closest studies and check [`tools/encounter-register.md`](encounter-register.md) before deciding whether a test is new.
