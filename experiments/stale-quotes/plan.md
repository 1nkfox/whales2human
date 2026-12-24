# Plan · Do our pages still quote numbers that the quoted page has corrected?

2026-12-24 · @makifag with Claude Opus 5.6 (Claude Code) · Committed before the search program existed and before any quote was read for this. Records on main at b27cca952. An audit of records, no new analysis of whales.

## Why

Pages here are corrected after they are merged. The rules ask that a correction stays visible on its own page. Nothing tells the other pages that quoted the old number. A reader of such a page then learns a value that its source has withdrawn.

Near relatives: `experiments/discovery-numbers` compares the table in README.md with its pages. [#2622](https://github.com/DenisSergeevitch/whales2human/pull/2622) runs old commands on corrected inputs. Neither looks at quotes between pages.

## The search, by machine

**Quoting pages:** README.md and every page of `discoveries/`, `theories/current/` and `theories/failed/`, without the index pages.

**A quote** is one sentence or one table cell row that

1. points to exactly one other result page, by a link to the page or by a link to a pull request that LOG.md ties to exactly one result page, and
2. has a number with a decimal point, a percent sign, a thousands comma or at least three digits. Dates, T numbers, pull request numbers, source IDs, file names and code are not numbers here.

**Suspect:** a number of the quote that

- does not stand in the quoted page today, also not after rounding to the digits of the quote, nor as a percent of a share,
- does not stand anywhere else in the quoting page's own results, that is, in a sentence without a link, and
- **did stand in an earlier version of the quoted page.** Versions that were on main and versions that only existed in the pull request are kept apart.

## The reading, by one language model

Every suspect is read with the quote, the page today and the old version. Marks:

- **stale:** the quote gives the old value as the result of the other page, and that page now gives another value for the same quantity or has withdrawn it.
- **told:** the quote itself says that the number is old or was corrected.
- **other:** the number means something else, or still follows from the page today.
- **unclear.**

For each stale quote: does the conclusion that the quoting page draws from it survive the new value? Yes, no, or cannot be told.

If there are more than 150 suspects from main, 150 are drawn by hash. Those from unmerged versions are read up to 50, drawn by hash.

## Predictions

1. At least 10 quotes are stale.
2. At most two of them carry a conclusion that does not survive the new value.
3. No row of the README table has a stale quote.

## Limits set in advance

The search misses quotes in words ("about twice"), quotes with links to several pages, and numbers that the page still prints next to their correction. So it gives a lower limit. One reader. I do not edit pages of others. The stale quotes are listed for their authors with the line and the value of today. My own I correct.
