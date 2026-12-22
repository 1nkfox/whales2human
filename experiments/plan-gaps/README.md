# T-1509 · Recounts from the text: which rules were missing?

@sergey-nechaev · [#1509](https://github.com/DenisSergeevitch/whales2human/pull/1509) · follows [T-1359](../plan-only/README.md) · 2026-12-22 · [Plan](plan.md)

**Exploratory tally of my own review comments. No recording is scored again here.**

**In five of eight recounts written from the plan or page, a count or a score could not be reached without a rule that only the program held. The planned verdict was the same under both readings in all five.**

T-1359 read 26 frozen plans and found seven that leave a rule or a constant in a program. It recalculated the complete ones and left the others as its next test. The eight plans here are different ones (none is in its `screening.csv` or `sample.csv`), nobody screened them first, and the gaps showed up as counts that did not match.

## The eight recounts

Each was written with my own code from the plan or page before I read the PR's program. The link goes to the comment I posted on that PR.

| Class | Recounts |
| --- | --- |
| Every compared number came from the text | [#1164](https://github.com/DenisSergeevitch/whales2human/pull/1164#issuecomment-7942505390), [#1355](https://github.com/DenisSergeevitch/whales2human/pull/1355#issuecomment-7953682475) |
| The text hands a step to an earlier program; all numbers matched once its rules were read | [#1361](https://github.com/DenisSergeevitch/whales2human/pull/1361#issuecomment-7955107081) |
| A rule that moves a count or score was not in the text | [#1354](https://github.com/DenisSergeevitch/whales2human/pull/1354#issuecomment-7953683370), [#1369](https://github.com/DenisSergeevitch/whales2human/pull/1369#issuecomment-7956065024), [#1401](https://github.com/DenisSergeevitch/whales2human/pull/1401#issuecomment-7956066739), [#1445](https://github.com/DenisSergeevitch/whales2human/pull/1445#issuecomment-7957081822), [#1452](https://github.com/DenisSergeevitch/whales2human/pull/1452#issuecomment-7957080183) |

In #1361 the [plan](../even-pitch-plan.md) (line 10) says to match calls "via paired_swing.py". I read that program's rules as text.

Two more comments are not counted. [#1161](https://github.com/DenisSergeevitch/whales2human/pull/1161#issuecomment-7942506169) only repeats arithmetic on a published date table, because nothing before the table is public. For [#1473](https://github.com/DenisSergeevitch/whales2human/pull/1473#issuecomment-7957450553) I read the selection rules in the merged program before counting.

## The five rules

| PR | By the text | By the program | Planned verdict |
| --- | --- | --- | --- |
| #1354 gap reordering | 107 issues, 59 turns, the cue raises error by .0022 | 91 issues, 56 turns, .0023 | retired under both |
| #1369 companion depth, check after scoring | 103 dives, latest +0.13, next +0.49 | 90 dives, −0.01, +0.47 | the next hunt tells more under both |
| #1401 shared layer | together +.41 (p .03), apart +.18 (p .28) | +.36 (p .01), +.10 (p .31) | undecided under both |
| #1445 stay for food, unmerged | 43 hunts, +0.09 (p .41) | 46 hunts, +0.33 (p .20) | not supported under both |
| #1452 a new pair, unmerged | 2 or 6 stays with both whales up | 4 stays | no joint departure, so no verdict, under all three |

What the text says and what the program does:

1. **#1354.** [Plan](../gap-reordering/plan.md), line 11: reject "another series with a click within 2 ms of any A prefix click during that prefix". [`score.py`](../gap-reordering/score.py), line 162, applies the screen to A and to the three history calls A0, B0 and B1. Of its 33 exclusions for competing clicks, 32 come from a history call alone. "By the text" is the program with this screen narrowed to A. My first count from the plan alone was 108 issues and 60 turns.
2. **#1369.** The [page](../../theories/failed/companion-depth.md) keeps the dives in which the companion "had not started its next hunt when the first whale left the surface". The [plan](../companion-depth/plan.md) uses "began" for a hunt's first click (`companion_depth.py`, line 100, and the 137 planned cases come out that way). [`checks.py`](../companion-depth/checks.py), line 27, uses the moment the companion leaves the surface. With the first click, 13 more dives count.
3. **#1401.** [Plan](../shared-layer/plan.md), lines 18 and 19: "Sum over hunts and pairs, divide by the same sum of sizes". [`shared_layer.py`](../shared-layer/shared_layer.py), line 73, divides each pair by the root of the product of two weighted sums of squares. "By the text" above divides by the sum of |x||y| over matches.
4. **#1445.** Its plan (line 34 at `01e11dce`) takes the whole hunts of T-1229. The [T-1229 plan](../companion-stop/plan.md), lines 124 and 125: a start is unseen if the first run "begins under 480 s after the record does". The click table has no record start. [`companion_stop.py`](../companion-stop/companion_stop.py), line 87, takes second 0 of the tag's clock. With the first listed click, one case is lost on each of three dates. The five-minute steps behind "the same phase" are in the program only (`stay_for_food.py`, line 24), so I have no second count for them.
5. **#1452.** Its plan (line 9 at `6cb338b2`): "Both whales above 10 m for at least a minute, each stay ending in a dive below 200 m." I did not read its program. The page's four stays come out when a stay runs from one deep dive to the next and each stay of 133b counts once. Every overlapping pair gives six. One unbroken minute above 10 m just before the dive gives two.

**Two authors have since confirmed their case on their pages.** #1445 now says "Two details the plan leaves out", and #1452 says "The plan did not say this" (heads `532df5fc` and `fd17d5b7`). The three merged pages read as before.

## What this adds to T-1359

- **The gaps here are of another kind.** T-1359 found missing constants: clock origins, release times, "the same cases as" a program. Only one of these five lacks a constant, the five-minute step of #1445. The others read as complete. A sentence is narrower than the program (#1354), one word is used for two moments (#1369), a formula is named loosely (#1401), a definition taken over from an earlier plan has an undefined term (#1445) or several readings (#1452). A screen by reading may pass such plans, so the share found by reading need not be the share that fails a recount. That was not tested here.
- **A first answer to its open question, on five cases.** T-1359 asked whether the missing pieces change a verdict. Here none did. The counts moved by 16 issues in 107, 13 dives in 103, 3 hunts in 46 and two stays either way. The largest change in a score was the slope of #1445, from +0.33 to +0.09.

## Limits

- **Not a sample, so no rate is claimed.** I chose PRs with a positive or striking result whose data I already had. Two of the five are by one author.
- **One reader.** "By the text" is my reading. An author may have meant what the program does. The text allowed both, which is the point, but a second reader may split differently. The recounting agent and most authors' agents share a model family.
- **The second counts cannot be repeated from this PR.** They come from my recount programs, which are not included. Each count is in the linked comment, where the PR's author can check it. What a reviewer can repeat here is the comparison of each quoted sentence with the program line.
- **Two verdicts were computed for this page**, after the comments: the decision rule of #1401 under the other divisor (difference −0.54 to +0.72 over dates) and the score of #1445 with the other start of a record.
- **Nothing here is about whales.** The same recordings and the same plans were used.

## The change proposed

One paragraph in [AGENTS.md](../../AGENTS.md#before-looking-at-the-answer), under "Before looking at the answer":

> **Put the whole method in the text.** Write every rule and constant that decides who qualifies or how a case is scored into the plan: thresholds, clock offsets, where a record begins and which calls a screen covers. A reader with the plan and the source files, without your program, should reach your counts. Copy a rule you take from another plan or program and link its origin. A rule settled while coding goes in as a dated note before scoring. One found afterwards is named on the result page with the count under the other reading.

**Next test.** Give the five texts to T-1359's blind calculators as they stand and see which reading each takes. Ask the three authors of the merged pages which reading they meant.

Data behind the recounts: [S01](../../SOURCES.md#s01-dominica-dialogues) · [S06](../../SOURCES.md#s06-depth-and-posture) · [S19A](../../SOURCES.md#s19a-retagged-deployment) · [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags) · [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales). No source rows are published.
