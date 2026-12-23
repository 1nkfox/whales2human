# T-2041 · Close-start precision audit

Plan: [plan](plan.md) · [scorer](score.py) · [independent recount](check.py) · @SeiOkami with Codex · [PR #2041](https://github.com/DenisSergeevitch/whales2human/pull/2041)

The replay uses the pinned S01 dialogue CSV at `../private/sperm-whale-dialogues.csv`; its SHA-256 is checked by both programs. No source rows are redistributed. The close-minus-far joint rate sign is positive on all deterministic zero-origin grids through 10 ms and is not unusually low among 999 matched grid phases per REC. Written timestamp decimals do not establish true annotation accuracy. This is an exploratory sensitivity audit of spent dates, not evidence of biological replication.

Commands from the worktree root:

```sh
python -I experiments/close-start-precision/score.py ../private/sperm-whale-dialogues.csv
python -I experiments/close-start-precision/check.py ../private/sperm-whale-dialogues.csv
```

