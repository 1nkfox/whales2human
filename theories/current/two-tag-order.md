# T02 · Two tags, one start

**Status: plan, written before any outcome was counted.** Owner [@gulldan](https://github.com/gulldan). Parent results [W03](../../discoveries/paired-starts.md) and [T02](shared-rhythm.md).

**Question.** When a second whale starts a call within 1.5 s of another, had the first call's opening gap even reached it?

[W03](../../discoveries/paired-starts.md) answered this from one recorder and had to assume who called and that both sounds travelled straight. On some days two whales carried tags at once, and both tags recorded the same calls. Each tag keeps its own order of arrival. Two witnesses in different places remove most of that assumption.

## Why two tags settle more than one

Take two calls, X and Y, from different places.

- **The tags disagree about which started first.** Then neither source had heard the other's first click when it began. A sound that left X cannot reach the tag near Y before Y's own sound unless Y had already started. No clock comparison between tags is needed. Each order is read on a single tag.
- **Both tags agree X started first, but on at least one tag Y starts before X's second click arrives.** Then Y's source had started before it could hear X's first gap. This is the W03 argument, now available at two places.
- **Y starts after X's second click on both tags.** Hearing the gap first is not excluded. It is also not shown.

These statements need the marked clicks to be first arrivals. They do not need role labels, tag-wearer identity or positions.

## The two explanations

- **Reactive entry.** The second whale starts because it heard the opening of the first call. Close starts should pile up after the first gap has arrived. Disagreements between tags should not occur.
- **Shared timing.** Both whales start on a common schedule or cue. Close starts should fall inside the first gap at least as often as just after it. Disagreements between tags can occur.

Earlier work reported that sperm whales overlap calls in exchanges ([Schulz et al. 2008](../../SOURCES.md)). **Expected direction: shared timing.** Starts inside the first gap will outnumber starts in the equally long window right after it, and at least one disagreement between tags will survive checking.

## What counts

Input is the [dialogue table](../../SOURCES.md#s01-dominica-dialogues) only. Row numbers count the header as row one. A tag is the first six characters of `REC`. A tag pair shares the three-digit day code. The alphabetically first tag is A.

1. **Copies of one call.** A row on tag A and a row on tag B are copies if they have the same number of clicks, at least four, every gap differs by less than 1 ms, and their time difference is within 1.5 s of the pair's clock offset. The offset is the most common whole-second time difference among rows that pass the gap rule. Use a tag pair only if at least five copies share that offset. If a row has more than one possible copy, drop every row involved.
2. **Arrival difference.** For each call, D is its time on B minus its time on A minus the offset. Calls from different places have different D.
3. **Pairs.** Two different calls recorded on the same tag pair whose first clicks are at most 1.5 s apart on at least one tag.
4. **Abstain** when the two calls may be one source. That is when D differs by less than 2 ms plus 6 ms for each second between the starts. Also abstain when both calls have the same number of clicks and every gap within 2 ms on tag A, which could be an echo or a double entry. Report how many pairs each rule removes.
5. **Read each tag separately.** Let s be the later start minus the earlier start on one tag, and g the first gap of the earlier call on that tag.
   - **Disagreement.** X is first by at least 1 ms on one tag and Y is first by at least 1 ms on the other.
   - Otherwise the tags agree that X is first. Take the tag where s is smaller. **Inside the gap** if s is at least 1 ms below g. **Just after** if s is at least 1 ms above g and below 2g. **Later** beyond 2g.
   - Anything within 1 ms of a boundary is unresolved and reported.

## Score, comparison and decision

- **Primary score.** I counts pairs inside the gap. J counts pairs just after it. The two windows have the same length for every pair.
- **Disagreements** are counted separately. Each one is a physical counterexample to reactive entry for that pair.
- **Reference.** If starts had no preferred lag within the 1.5 s window, a pair would be a disagreement or inside the gap with probability (g of X + g of Y + |difference in D|) / (3 s + |difference in D|). Report the sum beside the observed count.
- **Shared timing is supported** if I exceeds J on every date with at least 10 pairs in I + J, there are at least two such dates, and the pooled two-sided binomial p for I against J is below 0.01. **Reactive entry is supported** by the mirror image. **Anything else is inconclusive.** Fewer than 20 pairs in I + J overall is inconclusive.
- The claim that a close second start always follows the other call's first click **fails** if one disagreement survives the independent recount.

Calls in one exchange are not independent trials. The date is the unit for the decision. The pooled p is descriptive.

## Dates and what was already seen

Tag pairs exist on 2014-04-29, 2015-03-19 and 2015-03-31, which are development dates, and on 2015-04-01, 2015-04-10 and 2016-05-12, which [F04](../failed/dive-state.md) already scored for another question. Report the two groups separately and together. The later dates are not an unseen holdout. No setting is fitted on any date. The 1.5 s window and the second-click test come from W03, which used 2015-03-19 and 2015-03-31. W03's pair at rows 1990 and 1991 lies on a paired tag. Report totals with and without it.

**Examined before this plan.** The number of rows per role in each recording. For each tag pair, the clock offset, the number of copies, the spread of arrival differences pooled by role pair and the gap disagreement between copies. That check printed all dates. It showed that the two tags were timed independently. Medians of the largest gap disagreement on the development pairs were 0.08 to 0.27 ms, which set the 1 ms rule. **Not examined:** the lag between any two different calls, the order on either tag, or any count defined above.

## Checks that could overturn it

- Loosen the copy rule to 2 ms and drop the ambiguity filter.
- Keep only pairs with no other annotated start between them on either tag.
- Leave out each date in turn.
- A second implementation written from this page alone, compared pair by pair.
- For every disagreement, print both source rows from both tags so a reader can recount it by hand.

## Limits fixed in advance

A source is a place, not a named whale. An annotator may have marked a later arrival of a faint call. The partial annotation cannot show that nothing else was heard. A start inside the gap rules out one cue. It does not identify the cue the whale used, and it says nothing about intent or meaning.

[Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
