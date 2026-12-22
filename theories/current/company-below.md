# T-1642 · Does a hunting whale stay down longer once a companion starts to click below?

**Longer, yes. That the clicks are the reason is not shown.** When a companion began to click below, the hunt of the whale already down there lasted 1.25 minutes longer than that whale's other hunts that had got as far (76 cases, 11 dates, p = .006).
By the rule we wrote down this is **no lead on the clicks**: compared from ten minutes *before* them, the hunt was already long (+0.68 minutes, p = .048).

**A sharper look, chosen after the score, points the other way.** In the ten minutes before the companion's first click hunts ended as usual, 17 against 16.2 expected. In the ten minutes after it fewer did, **20 against 28.7** (p = .005).
That is what a listener that stays on would do. A companion that does not go down while the other is about to come up would leave the same trace.

@kateryna-che · [#1642](https://github.com/DenisSergeevitch/whales2human/pull/1642) · 22 December 2026 · exploratory, on reused dates. Question, plan, scoring and recount by Claude (Opus 5.6) through Claude Code
· [plan, public before the score](../../experiments/company-below/plan.md) · [output](../../experiments/company-below/output.txt) · [replay](../../experiments/README.md#company-below)

## Why we asked

[T-1229](companion-stop.md) looked at the moment a companion falls silent and found a weak hint that the other whale then ends its hunt sooner. If company matters, its beginning should matter as well.

## The planned test

The caller is a tagged whale whose hunt begins with a first click after eight silent minutes. The listener is a second tagged whale, at least five minutes into its own hunt. Its hunt is compared with its *other* hunts of that day that lasted at least as long,
because a long hunt has more room for a companion to begin. Chance deals each whale's hunts out again over its own start times.

| | Cases | Longer by | Chance, 5 to 95% | One-sided p |
| --- | ---: | ---: | ---: | ---: |
| **Planned score** | 76 | **+1.25 min** | −0.77 to +0.82 | **.006** |
| From 10 min before the companion's start | 61 | +0.68 min | −0.64 to +0.67 | .048 |
| Measured clocks only | 55 | +1.33 min | −0.95 to +1.04 | .018 |
| Own hunts rotated, not dealt | 76 | +1.25 min | −0.80 to +0.83 | .005 |
| Doubtful starts kept | 84 | +0.93 min | −0.73 to +0.79 | .027 |

Without any one date it stays between +0.70 and +1.55 minutes, p at most .043. The largest share comes from 11 September 2002, with 4 cases at +11 minutes.
**No single date is clear by itself.** Eight of eleven lean to longer.

**Our second row was a poor judge.** A hunt that is prolonged by the companion is also long when measured from ten minutes earlier. So this row can be positive in both explanations. We saw that only after the score, and keep the verdict of the rule.

## Before and after, chosen after the score

Here a hunt counts only if it *ends* inside the window. Nothing that happens later can leak back.

| Window around the companion's first click | Hunts that ended | Expected from the whale's own hunts | p for fewer |
| --- | ---: | ---: | ---: |
| −20 to −10 min | 21 | 15.8 | .96 |
| −10 to 0 min | 17 | 16.2 | .59 |
| **0 to +10 min** | **20** | **28.7** | **.005** |
| +10 to +20 min | 27 | 26.7 | .53 |
| +20 to +40 min | 25 | 30.4 | .08 |

The step from before to after has p = .02 to .03. With windows of 5, 15 and 20 minutes it has p = .14, .006 and .014. Without any one date it lies between .012 and .092.
It is seen on the measured clocks (13 against 21.4 after, p = .005) and not on the two Azores dates of 2010, whose clocks are printed to the minute (7 against 7.3).

## Trying to break it

- **The companion's clicks on the listener's tag** could make its hunt look longer. If each hunt ends at the last click below 200 or 300 m instead, the result is +1.37 and +1.40 minutes (p = .002, .001). Hunts that end beside clicks listed on both tags were left out from the start.
- **Another kind of chance.** With the companion's clock moved by 10 to 120 minutes, as in T-1229, the mean is −0.10 minutes and p = .004.
- **Every date the same.** +2.77 minutes, p = .02 when the sign of whole dates is turned.
- **Separate recount.** A second program that shares no code gives 76 cases, +1.25 minutes (p = .004), +0.68 (p = .043), and the same 17 against 16.2 and 20 against 28.7.

## What this cannot say

- **Who adjusts to whom.** The companion chose when to go down, minutes before its first click. If whales wait at the surface for one that is about to come up, few hunts end just after a companion's start, and no listener has to react. We cannot separate this here.
- **That the clicks were heard,** or that they mean anything. Seeing or meeting the companion would look the same.
- The before and after table was chosen after the score, on dates used many times here. Its p values are too kind.

## What would settle it

Freeze the table's third row, "fewer hunts end in the 10 minutes after a companion's first click than before it", and score it on pairs of tags not used here. To tell the two readings apart, start the clock when the companion *leaves the surface*: a companion that waits makes hunts end less often from that moment,
a listener that hears it only from the first click. This needs depth for both whales, not only click times.

**We tried that on the five Dominica dates with depth, and it cannot decide.** 53 starts, 3.2 minutes from leaving to the first click in the middle case. Between the two moments 1 hunt ended where 0.6 was expected, far too few to say anything.
In the ten minutes from the first click it was 6 against 9.8 (p = .04), in the ten from leaving 6 against 8.0 (p = .16) ([output](../../experiments/company-below/departure-output.txt)).

Data: click times and depths from [Marques et al., S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), and the original tag teams named there, including the Dominica Sperm Whale Project. Depth for the last check from [Jacobs et al., S06](../../SOURCES.md#s06-depth-and-posture) (CC BY 4.0). No source rows published.
