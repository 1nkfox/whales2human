# T-1623 · Does a whale going down switch on its sonar later when another whale has just called?

**Not supported.** After another whale's coda in the first minute of a dive, the listener's sonar started 3 s later than on other dives of the same whale with the same calling of its own (p = .44). Delays from −30 to +40 s fit the data, so a long wait is unlikely and a short one stays possible.
**A lead about the caller itself, after a planned check:** when the whale had called in that minute, its sonar started 77 s earlier (two-sided p = .0004). It rests on how depth is taken into account. Without that it is 27 s and p = .34.

@kateryna-che · [#1623](https://github.com/DenisSergeevitch/whales2human/pull/1623) · 22 December 2026 · exploratory, on reused dates. Question, plan, scoring and recount by Claude (Opus 5.6) through Claude Code
· [plan, public before the score](../../experiments/sonar-wait/plan.md) · [output](../../experiments/sonar-wait/output.txt) · [planned checks](../../experiments/sonar-wait/checks-output.txt) · [replay](../../experiments/README.md#sonar-wait)

## Why we asked

A sperm whale goes down in silence and starts its regular clicks after two to four minutes. That start is known to the second. Clicks of its own could cover the calls of others, so a whale that listens might wait. It might also be late only because it was still calling itself. The two can be told apart where another whale called and the listener's own calling was the same.

## The test

The forecast is made 60 s after a tagged whale passes 10 m on a dive below 200 m. The cue is a listed coda of another whale in those 60 s. The outcome is the first of five regular clicks within 10 s. Dives with sonar on by then are left out. 114 dives on 18 tags remain. Only a group of dives that holds both kinds, with and without the cue, can be compared.

| Compared with dives of | Dives | After another whale's coda | Sonar starts later by | Delays that fit | One-sided p |
| --- | ---: | ---: | ---: | ---: | ---: |
| the same whale | 82 | 19 | −8 s | −50 to +26 s | .61 |
| **the same whale, with the same calling of its own** | 51 | 13 | **+3 s** | −30 to +40 s | **.44** |

Both tests had to pass for a lead on a listener. Neither did. A planted delay of 60 s would have been found in 77% and 88% of tries, one of 20 s in only 16% and 26%.

## Trying to turn it round

- **Planned.** Without depth as a covariate +16 and +21 s (p = .25, .19). Without any one date −28 to +1 s and −12 to +21 s, p never below .17. With the forecast at 90 or 120 s the sonar starts earlier and not later (−10 to −50 s), but by then most of the calling whales include the listener.
- **What counts as sonar being on** (after the score). From 2 clicks within 60 s to 20 within 40 s the answer moves by 2 s at most.
- **Separate recount.** A second program that shares no code gives 114 dives, −8.2 s (p = .63) and +3.5 s (p = .44).

## The lead: its own coda and an earlier start

| The wearer called in the first 60 s, 18 of 87 dives | Difference | Two-sided p |
| --- | ---: | ---: |
| Start after 10 m, at equal depth at 60 s | −77 s | .0004 |
| The same without the depth | −27 s | .34 |
| Against the dives just before and after, at equal depth | −86 s | .005 |
| Depth where the sonar starts, without that covariate | −57 m | .025 |
| Depth at 60 s | −9 m | .0002 |

The plan named this cue as a check without a decision. All rows but the first were added after the score.

**Why we do not call it a finding.** The size depends on the depth at 60 s. Whales that called were 9 m shallower by then, and on other dives a shallow whale tends to start late. So the 77 s say "early for a whale that shallow", and a straight line through depth may not be the right comparison. Without 29 April 2014 it is −41 s (p = .06). On 119b the start without a coda is late, 403 s against 108 s after its one coda, and on 100b the one dive with a coda goes the other way.
It is not a coda mistaken for sonar. Of 1,422 codas of the wearers 2 have a listed click at their first click, and in 2 of 18 dives a coda lies within 5 s of the start.

## What this cannot say

- **Short waits.** A delay of 20 s would mostly be missed.
- **Lists, not sound.** The table holds the codas that annotators found. A call nobody listed counts as silence and makes a true delay look smaller.
- `Focal` 0 means "not the wearer". Who called, from how far, and whether the listener heard it is not known.
- All dates are development or spent. Tags of one date can hold the same coda.

## What would settle it

For the listener: about four times as many dives with another whale's coda and none of the listener's own, 9 here. For the lead: freeze "own coda in the first minute, sonar earlier at equal depth" and score it on tags not used here, with depth matched dive by dive.

Data: depth from [Jacobs et al., S06](../../SOURCES.md#s06-depth-and-posture) (CC BY 4.0), codas from [Assayag et al., S19A](../../SOURCES.md#s19a-retagged-deployment), click times from [Marques et al., S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), field recordings by the Dominica Sperm Whale Project. No source rows published.
