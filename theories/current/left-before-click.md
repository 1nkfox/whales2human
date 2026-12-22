# T-1384 · Most second whales had left the surface before the first click, often together with the first whale

**Read from pressure, 10 of 14 second whales had left the surface before anyone clicked** (by luck 2.7, p = .002). Our rule asked for 80% to
rule out the first click as the cue. It was 71%, so the verdict is **mixed**.

**Found after the score: companions often leave at the same moment.** Of 28 dives begun while the companion was also up, it left within
**10 seconds in 8** (by luck 0.2) and within a minute in 11 (by luck 1.1). The first sonar click comes about two and a half minutes later.

@tutaf with Claude Opus 5.6 · [#1384](https://github.com/DenisSergeevitch/whales2human/pull/1384) · [plan, committed before the score](../../experiments/left-before-click/plan.md) ·
[output](../../experiments/left-before-click/output.txt) · [replay](../../experiments/README.md#left-before-the-click). Exploratory: five dates used here before.

## The question

@Danikanik asked in [#1362](https://github.com/DenisSergeevitch/whales2human/pull/1362) whether the first whale's sonar tells its companion to dive. Without
departure times, that page assumed a descent of 2 m/s: 14 of 38 had certainly left before the click and 24 stayed open. It names tags with pressure as the way to
settle those. Five of its nine dates have them ([S06](../../SOURCES.md#s06-depth-and-posture), Jacobs et al.).

## The planned score

Same joint starts, by the same rule. A whale leaves when it is last above 10 m.

| Second whale left before the first click | Seen | By luck | p |
| --- | ---: | ---: | ---: |
| **All 14 with pressure** | **10** | **2.7** | **.002** |
| Beside clicks on both lists | 7 of 7 | | |
| Other starts | 3 of 7 | | |

- **The 2 m/s estimate was good.** It finds 9 of these 10 and is never wrong the other way. So pressure closes one open case here, not most of them.
- **The four that left after the click are what luck gives** (5.4, p = .78).
- **The seven starts beside shared clicks lean the result.** They were picked by both whales being under water. Among the others it is 3 of 7.
- **The line for the surface does not matter.** Above 5, 25 or 50 m it is 10 of 14 as well.

## Leaving together

Chosen after the score. Every dive counts here, not only joint starts.

| Companion leaves after the first whale | Seen, of 28 | By luck | p |
| --- | ---: | ---: | ---: |
| Within 10 s | **8** | 0.2 | .001 |
| Within 60 s | **11** | 1.1 | .001 |
| Within 60 s, stricter chance | 11 | 2.1 | .00001 |
| Within 60 s, both stays at the surface under 25 min | 8 of 22 | 1.9 | .0003 |

By luck: one whale's day moved by 20 to 90 minutes, 999 times. The stricter chance leaves both whales up at the same time, as they were, and lets the companion leave
at any moment of its own stay.

- **Without any one date** it still holds, p at most .004.
- **Not only after long rests.** [#1357](https://github.com/DenisSergeevitch/whales2human/pull/1357) found that common starts after a rest explain why companions hunt
  together, with no sign of anything dive by dive, and noted that a weak pull could be missed. After ordinary stays at the surface we see 8 where 1.9 are expected.
- **No crowd after the click.** On dives with a listed first click, 3 companions leave in the two minutes after it, against 2.1 by luck.
- **Counterexample: 19 March 2015.** None of 9 there. Two of its three pairs also [dive out of step](https://github.com/DenisSergeevitch/whales2human/pull/1363).
- **Neither whale always goes first.** On 2 and 31 March 2015 each of the two did, 3 to 1.

## What it does not say

- **Not how they do it.** A click cannot start a dive that began before it. Sight, touch, a coda at the surface or plain habit all could.
- **Not that whales dive together in general.** These clocks exist because both tags heard the same sounds, which favours pairs that were close.
- **Few cases.** 14 starts and 28 dives on five dates. Dives of one pair are not independent.
- **A later click is not excluded** for the pairs that do not leave together.
- A second program by the same agent, sharing no code, gives 10 of 14, and 8 pairs of departures within 10 s.

## What would settle it

Sound from the last minute at the surface before these joint departures, against the same whales' minutes at the surface when only one leaves. If a coda or another sound
comes before the joint ones more often, that is a candidate for a signal to go.
