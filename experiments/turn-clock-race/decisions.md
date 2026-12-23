# Pre-score implementation note

2026-12-23 · @SeiOkami with OpenAI Codex

The date metadata audit found S19A dates encoded as day-month-year, including the literal Hebrew month names מרץ (March) and מאי (May). One tag, sw061b, has both 02-03-2015 and 02-מרץ-2015. The frozen text described normalizing separators and requiring a unique date. Canonicalize those two month names before requiring one calendar date per tag, then emit ISO dates. This preserves the intended grouping without dropping a duplicated spelling. The metadata audit read source headers, tag prefixes and Tag/Date fields. No clock support or prediction outcome was examined.

Before fitting, count the prefix-eligible rows with differing profiles regardless of the personal probability or target label. This upper bound must have at least ten rows on each of five dates for the stricter primary support criterion to be reachable. If it falls short, stop before modelling and run the independent upper-bound count. No gate is changed.
