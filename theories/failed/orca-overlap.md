# T-2747 · When two killer whales call at once, do they use the same kind of call?

**No sign of it. Of 406 pairs of calls that overlap in time, 126 were of the same type. The calls around them foretell 127** (ratio 0.99, 95%
range 0.79 to 1.16). By the rule fixed beforehand the answer is "no".

**We read this "no" more narrowly than the plan did.** It speaks against much copying: had one call in five been copied, the ratio would be about 1.45 or
more. It does not safely exclude one in ten. One of our two tables also hides some same-type pairs. And it says nothing about a whale that waits for
the other to finish.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2747](https://github.com/DenisSergeevitch/whales2human/pull/2747) · 24 December 2026 ·
[plan, public before the score](../../experiments/orca-overlap/plan.md) · [score](../../experiments/orca-overlap/score.txt) ·
[checks chosen after it](../../experiments/orca-overlap/after.txt)

## Why overlapping calls

Resident killer whales have a fixed list of call types. [Miller and others (2004)](https://doi.org/10.1016/j.anbehav.2003.06.017) followed one family of three
with a towed line of hydrophones that told the callers apart. Neighbouring calls of two whales, up to 19.6 s apart, were of the same type 50 times, 41.6 by chance (p = .018).
The paper does not say how many of these overlapped.

In nearly all other tables nobody knows who called. A row of equal calls may then be two whales answering, or one whale repeating itself. But one
whale cannot begin a call while its last one still sounds. So two calls that overlap come from two whales. If whales copy each other at once, such
pairs should be of one type more often than the calls 10 to 120 seconds away foretell.

## Result

| | Pairs | Same type | Expected | Ratio (95% range) |
| --- | ---: | ---: | ---: | --- |
| **Overlapping calls, both tables (planned)** | 406 | 126 | 127.3 | **0.99 (0.79 to 1.16)** |
| Iceland, 14 tag blocks | 261 | 89 | 83.3 | 1.07 (0.87 to 1.28) |
| Southern Residents, 18 dates | 145 | 37 | 44.1 | 0.84 (0.48 to 1.16) |
| Against calls only 1.5 to 10 s away | 377 | 111 | 126.6 | 0.88 (0.65 to 1.05) |
| *Next call within 5 s, Iceland (one whale or two)* | 3,258 | 913 | 1,111 | 0.82 (0.69 to 0.98) |
| *Next call within 5 s, Residents (one whale or two)* | 2,032 | 1,099 | 817 | 1.34 (1.21 to 1.50) |

About 7% of all listed calls are in such a pair. 15 more pairs had too few calls around them and were left out. Three Iceland blocks and
three Resident dates hold 292 of the 406 pairs. The planned stricter cuts agree: pairs that cannot be one call marked twice give 1.05 (0.84 to 1.25), pairs of unlike
length 0.96 (0.76 to 1.13). A second program that shares no code gives the same counts and expected values.

## What weakens it (found after the score)

1. **One date carries the "no".** On 29 September 2015 at Roberts Bank 1 of 46 pairs is of one type, 9 expected. Without this date the ratio is 1.06 and the
   upper end 1.202, just over the planned limit of 1.2. Without any other single unit the "no" stays.
2. **Same-type calls were sometimes put into one box.** Notes of the Residents' listeners read "two consecutive S36 calls" or "two overlapped S12 calls" beside a
   single box. There are 46 such notes, and we counted only 37 same-type pairs. Most say "consecutive", so they may not overlap at all. If every one were an
   overlapping pair, and boxes labelled with two types were added too, both tables give **1.10 (0.98 to 1.24)**. That is the most this flaw can hide among noted boxes.
   Boxes without a note we cannot see.
3. **The Iceland table alone is undecided** (upper end 1.28). It keeps only clear calls "with little or no overlap", so many pairs are missing.
4. **A small effect was easier to miss than the plan says.** The plan's trials gave "no" in none of 200 tables with 10% of calls copied. With whales that repeat themselves more, or that have
   partly different lists, it is 17 to 20%. With 20% copied it stays at none.
5. **Late starts are open.** In Iceland, calls that begin a second or more after the first match more often (34 of 80, 26.4 expected, ratio 1.29, 0.83 to 1.50). A
   whale that needs a second to choose would do this. The range includes 1, the Residents show 3 of 33 (6.2 expected), and we looked at six such cuts.

"Copied" here means that a call starting within 3 s of another whale's call takes over its type.

## What it means for tables without callers

Among the Residents the next call is of the same type a third more often than expected. This looks like answering. The pairs that surely come from two whales
do not show it: 0.84, or 1.13 (0.99 to 1.35) with every doubtful box counted as a match. So part of such rows is probably one whale repeating itself, but the
ranges are too wide to say how much. In Iceland the next call repeats *less* than expected. [Selbmann and others](https://doi.org/10.1038/s41598-023-48349-1), who made the table, found
fixed sequences of different types there.

The same doubt holds for sperm whale codas wherever a caller is only a number or is inferred. In [T-131](matched-reply.md) a match with an older coda, which cannot be a reply, foretold as much as a
match with the last one, and the page points to a shared list and mood. Overlapping codas can be tested in the same way: first ask whether two codas that one whale cannot have
made share a type more than those around them.

## What it cannot show

- Answers after the other whale has finished. The finding of Miller and others covers these too and stands as it was.
- Who copies whom. A pair looks the same with time reversed.
- What a "yes" would have meant: in our trials a mood of 15 s shared by the group passes for copying.
- Anything about whales too far away or calls too faint to be typed. We listened to no sound.

## Next test

A table with the caller known: four or more dates of an array with call types, and at least as many exchanges as pairs here. The Norwegian
[WhaleSonic](https://doi.org/10.64898/2026.11.02.763576) recordings (78 hours, four buoys that give directions) could supply it. Nobody has published call types for them.
We found no open table with callers or directions and call types in time order. Miller's team holds the one of 2004. The annotations of
OrcaLab's Orchive (some 3,000 typed calls, by the archive's own account) sat on a server that did not answer on 24 December 2026.

## Sources

- Anna Selbmann, Filipa Samarra, Patrick Miller and others (2023), [Call combination patterns in Icelandic killer whales](https://doi.org/10.1038/s41598-023-48349-1), *Scientific Reports* 13, 21771,
  supplement 1, CC BY 4.0.
- DCLDE 2027 killer whale annotations, [doi:10.25921/15ey-mh50](https://doi.org/10.25921/15ey-mh50), CC BY 4.0, described by [Palmer and others 2025](https://doi.org/10.1038/s41597-025-05281-5). Tables of SMRU Consulting,
  JASCO for the Vancouver Fraser Port Authority, and SIMRES.
- Checksums in [inputs.sha256](../../experiments/orca-overlap/inputs.sha256). No source rows are published here.

Replay: commands in the [plan](../../experiments/orca-overlap/plan.md#replay), then `python3 -I after.py MOESM1.csv DCLDE_FOLDER 200`. After the score one line of `overlap.py` changed, so that `after.py` can load
it without running it.
