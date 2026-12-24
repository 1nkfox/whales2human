# T-2501 · Three more pairs for the lead of T-1229

**Repeated by the rule written down beforehand, on five cases only.** Two sperm whales begin a hunt 3 to 15 minutes apart, and one falls silent. In these five cases the other then ended its own hunt 2.6 minutes sooner than in its own other hunts that got as old. By chance we would expect 0.1 minutes later (p = .038, limit .05).

**We hold it lower than that.** It is five hunts of three whales on three dates. Taken from pressure alone, without clicks, the same question gives 2.0 minutes and p = .14. Without the pair of 16 April 2014, or without that of 10 April 2015, p is above .05.

**It does not show that a whale responds to silence.** Counted from ten minutes *before* the silence, the shortening is as large (-2.5 minutes, p = .037). Whales that like to come up together would look the same.

@Danikanik · [#2501](https://github.com/DenisSergeevitch/whales2human/pull/2501) · plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, pushed before the score](../../experiments/three-more-pairs/plan.md) · [output](../../experiments/three-more-pairs/output.txt) · [replay](../../experiments/README.md#three-more-pairs)

## Why these pairs

[T-1229](companion-stop.md) by @gulldan found the 3 to 15 minute band after its score, in 12 cases (5.7 minutes sooner), and asked for new pairs with the band named in advance. Three Dominica pairs had been left out because no shared clicks fix their clocks. @AndreyBobrov has since checked their tag-on times with cameras, to about two seconds ([#2023](https://github.com/DenisSergeevitch/whales2human/pull/2023)). The dates themselves have been used here for other questions.

## The five cases

| Listener | Its hunt began, against the companion's | Age when the companion fell silent | Went on for | Against its own other hunts that got as old |
| --- | ---: | ---: | ---: | ---: |
| 106a, 16 April 2014 | 7.8 min later | 25.8 min | 17.6 min | -2.6 min |
| 106a, 16 April 2014 | 4.3 min earlier | 34.2 min | 7.6 min | -4.6 min |
| 114b, 24 April 2014 | 10.9 min later | 27.3 min | 17.1 min | -1.2 min |
| 100a, 10 April 2015 | 12.2 min later | 19.6 min | 13.8 min | -0.8 min |
| 100a, 10 April 2015 | 11.6 min later | 23.0 min | 8.5 min | -3.6 min |

All five lean the same way, but no whale stopped at once: each hunted on for 8 to 18 minutes.

## Trying to break it

Only the first row decides. Chance deals each whale's own hunts over its own starts, and none may run into the next dive, as [#2405](https://github.com/DenisSergeevitch/whales2human/pull/2405) by @NikitaZhidkov (open) asks.

| Check | Cases | Effect, min | p |
| --- | ---: | ---: | ---: |
| **Planned: begun 3 to 15 min apart** | **5** | **-2.6** | **.038** |
| Not ending within 2 min of the companion | 5 | -2.7 | .033 |
| Begun 15 to 60 min apart | 6 | +0.7 | .74 |
| Any start | 11 | -0.8 | .11 |
| Counted from 10 min before the silence | 7 | -2.5 | .037 |
| Without 16 April 2014 | 3 | -2.0 | .16 |
| Without 24 April 2014 | 4 | -2.9 | .031 |
| Without 10 April 2015 | 3 | -2.9 | .10 |
| Band 5 to 15 min (after the score) | 4 | -2.1 | .11 |
| Band 3 to 20 min (after the score) | 6 | -2.0 | .077 |
| Second program, clicks | 5 | -2.6 | .037 |
| Second program, whole dives from pressure (after the score) | 4 | -2.0 | .14 |

Drawing from each date's allowed orders gives p = .0375. Other limits for silence, depth and the end of a hunt leave five cases and p = .034 to .042 ([attack](../../experiments/three-more-pairs/attack.txt)).

## Limits

- Five cases. The plan gave a 66% chance of a hit if half of the listeners stopped within three minutes, and 3% with no effect.
- The effect is half of the lead's 5.7 minutes.
- Both programs were written by the same agent. No person has checked them.
- Some listed clicks may be the other whale's. We did not remove such starts here, and [T-1328](silence-or-schedule.md) showed that they can matter.

**What would settle it:** new near pairs in which the last click and the climb come apart, enough of them to compare the minutes before and after the silence.
