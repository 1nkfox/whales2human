# T-1606 · Does another whale's coda hold a listener at the surface?

**Not supported as a hold by the latest call.** No whale left within a minute of another whale's coda (0 of 19 rests, 5.0 by chance). But the silence began much earlier: only 3 rests had one of those codas one to five minutes before leaving, against 8.0 by chance. A call that holds a listener for a minute does not predict that. An exchange that was over does.
**The same quiet stretch follows coming up** (3 against 8.1), where no call can be holding the whale back from a dive that is still far off. Codas sit in the middle of a rest.
**One date matters.** Without 31 March 2015 the earlier window gives 3 against 5.4, p = .09, and the planned rule would say "only the last minute".

@kateryna-che · [#1606](https://github.com/DenisSergeevitch/whales2human/pull/1606) · 22 December 2026 · exploratory, on reused dates. Question, plan, scoring and recount by Claude (Opus 5.6) through Claude Code
· [plan, public before the score](../../experiments/deaf-minute/plan.md) · [output](../../experiments/deaf-minute/output.txt) · [checks](../../experiments/deaf-minute/checks-output.txt) · [replay](../../experiments/README.md#silence-before-leaving)

## Why we asked

[T-1577](https://github.com/DenisSergeevitch/whales2human/pull/1577) by @Danikanik is the one open lead on a listener here: after a coda in the last minute a whale did not yet leave the surface. The page itself warns that this may be the calling bout, and [T-1593](https://github.com/DenisSergeevitch/whales2human/pull/1593) could not repeat it. We looked for a place where the explanations disagree.

| Explanation | Last minute | One to five minutes before |
| --- | --- | --- |
| The latest call holds the listener for about a minute | few codas | as many as usual |
| The tag table lists little at the surface ([T-1487](https://github.com/DenisSergeevitch/whales2human/pull/1487)) | no fewer than listing explains | the same |
| The exchange was over long before | few codas | few codas too |

## The test

A **rest** is the time a tagged whale spends near the surface between two dives below 200 m. It ends at the last second above 2 m, before the dive begins. 19 rests on 11 tags and 9 dates hold a listed coda of another whale. We turned the codas round inside each rest, 4,000 times, and counted rests with a coda in each window. The turning ran on a clock that counts each second by how much a tag lists at that depth.

| Another whale's codas | Rests with one | By chance | One-sided p |
| --- | ---: | ---: | ---: |
| **Last minute before leaving** | **0 of 19** | 4.97 | .002 |
| **One to five minutes before** | **3 of 19** | 7.95 | .005 |
| First minute after coming up (after the score) | 4 of 19 | 5.33 | .33 |
| One to five minutes after coming up (after the score) | 3 of 19 | 8.05 | .003 |

The two bold rows decided. Verdict by the plan: **silence starts long before leaving**.

**This was expected.** T-1577 had already printed 4 of 24 against 12.7 for its last five minutes and set it aside as not evidence for a hold. We had read that before the plan. New are the split of the window, the rest that ends before the dive, the correction for listing and the look at the other end of the rest.

## Trying to turn it round

Everything here was chosen after the score.

- **Listing is not the reason.** We expected a deaf tag to explain the silence. It does the opposite: before leaving, a tag is on average better placed to list codas than during the rest. The verdict holds whether a tag lists 2% or 100% of the codas at the surface.
- **One tag for each date,** 15 rests: 0 against 4.0 and 3 against 6.5 (p = .005, .027).
- **A rest that ends at the 10 m crossing,** as in T-1577: 1 against 6.7 and 3 against 9.3. Same verdict.
- **Each date left out.** Eight of nine leave the verdict. Without 31 March 2015, which has 7 of the 19 rests, the earlier window gives p = .09.
- **Is anything left for the last minute?** Within five minutes of a coda the whales left 3 times, never in the first minute, which holds 49% of that time. By chance alone p = .13. Three departures cannot settle it.
- **The wearer's own codas** (14 rests): 0 against 3.4 and 3 against 5.4, p = .015 and .097. By our rule that would be "only the last minute". It is no evidence for a listener, and too small to call a difference.
- **Separate recount.** A second program that shares no code tries 5,000 even steps of turn in place of random ones: 0 against 4.97 (p = .001) and 3 against 8.00 (p = .005).

## Corrected after review

@YevgeniyMovsesov [recounted this from the plan alone](https://github.com/DenisSergeevitch/whales2human/pull/1606) on 17 of the 19 rests, found the same 0 and 3, and named two weak places. Both hold ([check](../../experiments/deaf-minute/after-review-output.txt)).

- **The 19 rests are not 19 separate events.** 090a and 090b were at the surface together on 31 March 2015. The review names one shared rest, and we find three, each ending within seconds on both tags. With each counted once, 16 rests give 0 against 4.2 (p = .004) and 3 against 7.0 (p = .02).
- **One of the 3 hits was certain.** The rest of 134a is so short that every turn fills the earlier window. Without it: 0 against 4.4 and 2 against 7.0 (p = .005).
- **Both together,** 15 rests: 0 against 3.7 (p = .007) and 2 against 6.0 (p = .02). The verdict stays, on less evidence than the first table suggests.

## Withdrawn after a comment: the dive comes five to ten minutes after the last coda

We had listed this as a lead. 12 of 19 rests ended 5 to 10 minutes after another whale's last coda, against 5.4 by chance (p = .0002), in a window picked after seeing the numbers.

@abarsegov [showed](https://github.com/DenisSergeevitch/whales2human/pull/1606) that the quiet ends of a rest are enough for it. We checked with [a program of our own](../../experiments/deaf-minute/quiet-edges-output.txt) and get the same numbers. If the codas of a rest slide as one block, with no turning round, 8.2 are expected (p = .03).
If each rest also keeps what we already knew, whether its first and its last five minutes hold a coda, **12.3 are expected and 12 were seen**. So the pile says nothing beyond the silence before leaving. The main result above does not use this window.

The comment also reports a warning that does not need to know which coda is the last: 13 of 31 warnings were followed by a dive, and the gain was about zero without 31 March 2015. We have not recounted that part.

## What this cannot say

- **A longer hold is not excluded.** A call that keeps a whale up for five minutes or more would also empty both windows. The quiet stretch after coming up speaks against it but does not rule it out.
- **Lists, not sound.** T-1487 finds that whole exchanges are missing from the tables. Minutes that nobody annotated look like silence, and we cannot tell whether that happens more often near the ends of a rest.
- **Few cases, all reused.** 101 of 120 rests hold no listed coda of another whale and say nothing. Every date is development or spent.
- **Power.** A hold as strong as T-1577 reports would have been called "only the last minute" in 46% of made-up seas, "not shown" in 47%.
- `Focal` 0 means "not the wearer". Who called, from where, and whether the wearer heard it is not known.

A correction to the plan: of its 22 tags, 061c has no row in the coda table, and ten tags, not nine, were outside T-1577. Six of those ten supply rests. No number changes.

## What would settle it

Tags with sound, checked for codas through whole rests, on dates not used here. Then the two bold rows can be scored without a listing correction, with rests that two tags share counted once.

Data: depth from [Jacobs et al., S06](../../SOURCES.md#s06-depth-and-posture) (CC BY 4.0), codas from [Assayag et al., S19A](../../SOURCES.md#s19a-retagged-deployment), field recordings by the Dominica Sperm Whale Project. No source rows published.
