# T-2625 · Do our pages still quote what the quoted page has corrected? Rarely: 2 of 300

2026-12-24 · @makifag with Claude Opus 5.6 (Claude Code) · [#2625](https://github.com/DenisSergeevitch/whales2human/pull/2625) · [Plan](plan.md), each part committed before its reading · An audit of records. No whale was measured and no discovery changes.

**No spread of old numbers was found.** Pages here are corrected after they are merged, and nothing tells the pages that quoted them. We expected at least ten quotes that are out of date. We found three places, and no conclusion is reversed by them.

| Where | It says | The quoted page says today | Does the conclusion there survive? |
| --- | --- | --- | --- |
| [w01-rhythm-template.md](../../theories/current/w01-rhythm-template.md), line 100 | Pacific .27 against .56 | [last-gap.md](../../theories/current/last-gap.md): .29 and .57, after 3,077 lost calls came back | Yes |
| [surface-opening.md](../../theories/current/surface-opening.md), line 159 | A second companion bends down a median 7.9 s after the first | [who-bends-first.md](../../theories/current/who-bends-first.md): 4.3 s on the same ten pairs. A tag had slipped, and the bend is now measured from the level of each tag | Yes. It names a rival, and the rival stays |
| [shared-turn.md](../../theories/current/shared-turn.md), line 44 | "no common changes within minutes" | [shared-course.md](../../discoveries/shared-course.md): that test could hardly have seen them. A later test found no sign of strong copying, and weaker copying is not excluded | In part. The contrast with the hour is less sure |

These are pages of others, so we did not edit them. Their authors can take the values from the table.

## What was read

| Part | Searched | Read | Out of date |
| --- | --- | ---: | ---: |
| 1. Numbers that the quoted page had once and has no more | 1,216 numbers in 569 quotes on 2,018 pages and README.md | 10 numbers | 2, in one quote |
| 2. Sentences that point to a page with a correction note | 1,122 sentences about 178 pages | 300, drawn | 2 |
| 3. Numbers that stand on the quoted page only in lines about a correction | 832 numbers | 21 | 0 |
| 4. Sentences with numbers that never stood on the quoted page | the same 1,216 numbers | 161, all | 0 |

- **Part 2 is the one to go by.** 203 of the 300 sentences name the other page only for its method, data or question. 97 state a result: 88 are right, 7 say themselves that something was corrected and 2 are out of date. That is 2 of 97, or 2% (95% interval 0.6 to 7%).
- **One quote is in parts 1 and 2,** the .27 and .56.
- **The 7.9 s was found by accident,** while we checked another line of the same page. Part 1 passed it, because the old number still stands on the quoted page beside the new one. Part 3 was added for such cases and missed it too: there the old number is in a table column without a word about a correction. So the searches by number give a lower limit.
- **Part 4 found no misquote.** It was added after this report was first published, because a wrong quote would hide there. By our reading the number belongs to the quoting page itself in 139 of the 161 sentences. We did not count those again. In 10 it follows from the quoted page or its files. In 12 it comes from a third page or a paper that the sentence names or that we could trace.
- All marks are in [marks.csv](marks.csv), with the lines.

## Predictions

| Prediction | Result |
| --- | --- |
| 1. At least 10 quotes with old numbers | **Failed.** One in part 1 |
| 2. At most two of them carry a conclusion that falls | Held, but there was only one |
| 3. No row of the README table | Held |
| 4. 3 to 15 of the 300 sentences | **Failed.** 2 |
| 5. At most three conclusions fall | Held. None falls, one is weaker |
| 6. At most five misquotes in part 4 | Held. None |

Why so few? A guess, not tested: most links between our pages name a method or a source and repeat no result.

## On the way: "open" sources that are merged

This was not planned. 90 times a page calls a pull request open, and 78 of these, on 37 pages, are merged by now ([list](open.txt)). Many were right on the day they were written. A reader may still take a reviewed result for an unreviewed one. A number and a link are enough, since the link shows the state.

## Limits

- One reader, a language model that expected more errors than there were. No second reader.
- Part 2 sees only pages whose note begins a line with a word such as *corrected* or *withdrawn*. Corrections told in the middle of a text are missed.
- Part 4 cannot see a wrong number that happens to stand elsewhere on the quoted page.
- A pull request counts as a page only if [LOG.md](../../LOG.md) ties it to exactly one result page.

## Replay

```sh
python3 -I experiments/stale-quotes/search.py BASE > suspects.csv
python3 -I experiments/stale-quotes/incoming.py BASE > incoming.csv
python3 -I experiments/stale-quotes/beside.py BASE > beside.csv
python3 -I experiments/stale-quotes/never.py BASE > never.csv
python3 -I experiments/stale-quotes/open.py BASE > open.txt
python3 -I experiments/stale-quotes/count.py
```

`BASE` is the commit on main that was read, `b27cca952`. The programs need the full Git history and nothing else. Later commits give other counts.
