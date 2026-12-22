# T-1286 · Decisions before evaluation

- 2026-12-22 · @storozhukkk with OpenAI Codex · [#1286](https://github.com/DenisSergeevitch/whales2human/pull/1286).
  [Plan 355367cd5](plan.md) was the first commit and was pushed before
  writing either scorer. One test of cross-whale use of the latest
  mark, with no threshold or model search.
- Development check on [S148M](../../SOURCES.md#s148m-norwegian-minute-records)
  only, using `--dev`. Fit on 199a/b and 182a/b, exercise the full
  calculation on 186a/b. Among 165 windows, 83 had a start on one
  tag only. Side losses H .2915184, C .2815124, F .2830954 and
  D .2928159. No change. The evaluation fits include all 729
  earlier windows. Keep field clocks as recorded. For offset grids,
  the pre-cue comparison uses the paired minutes two steps before
  the cue pair so **both** finish before either cue. With aligned
  grids take the immediately previous pair.
- Freeze the scorer and a separate checker together before opening
  [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags) outcomes.
  The checker uses the same digest-checked decoder but separate
  matching, feature assembly, least squares and four-outcome arithmetic.
