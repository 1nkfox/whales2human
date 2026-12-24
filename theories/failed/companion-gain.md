# T-2544 · A companion has just come up, or gone down. Does that help to say what this whale does next?

**Hardly. Knowing it saved 0 wrong forecasts in a hundred (between 1 fewer and 1 more).** A sperm whale's own clock already tells, right in 85 of 100 cases, whether it will come up or leave the surface within the next ten minutes. Its companion's last move took a further **1.2%** off the squared error (−1.0 to +3.5). Before the score we had called anything surely below 5% *too small to matter*.

**This is mostly an answer about eight whales of the Gulf of California.** They supply 1,037 of the 1,183 cases. The 146 cases from Dominica and the Bahamas alone are undecided (+9.8%, −2.2 to +19.5).

**Companions do act together, but too fast to be a forecast.** In the first ten seconds after a companion left the surface, 14 whales followed, against 4 by chance. By the next whole minute little is left to foretell.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2544](https://github.com/DenisSergeevitch/whales2human/pull/2544) · 24 December 2026 · [plan, public before the score](../../experiments/companion-gain/plan.md) (`abd5238fb`) · [output](../../experiments/companion-gain/output.txt) · [checks after the score](../../experiments/companion-gain/after.txt) · [replay](#replay)

## Why we asked

The project looks for something one whale does that foretells another's next move. Most pages answer yes or no. We asked **how much** it is worth, for one move that every sperm whale makes again and again: up, or down.

The closest page is [T-1577](../current/next-move.md). It tried one cue of a companion on six Dominica dates and found +.020 bits per departure (p .09). It gave no range and no upper limit.

## The test

1. A companion has just come up while this whale is still below. Or it has just gone down while this whale is still up. That is one **case**.
2. **Own forecast.** Will this whale do the same within ten minutes? It knows how long the whale has been in its present state, its usual and last dives and rests, and where recorded its depth and whether it is rising. It is always trained on other dates.
3. **Told forecast.** The same, plus one number for "a companion came up" and one for "a companion went down", also learned on other dates.
4. **Comparison.** The same companion, with its record moved by 30 to 120 minutes. That keeps the day and its busy hours, and breaks only the moment.

No sound is used. A hunting whale clicks nearly all the time and stops on its way up, so another whale could hear these moves. This test cannot tell whether it did.

## Result

| | Cases | Followed within 10 min | Own forecast wrong | Squared error taken off, beyond a moved companion | Wrong forecasts fewer in 100 |
| --- | ---: | ---: | ---: | ---: | ---: |
| **All (decides)** | **1,183 on 24 dates** | 46% | 14.6 in 100 | **+1.2% (−1.0 to +3.5)**, p .050 | **−0.1 (−0.8 to +0.5)** |
| Companion came up | 840 | 36% | 14.5 | −0.4% (−1.2 to +0.4), p .79 | +0.1 (−0.7 to +0.7) |
| Companion went down | 343 | 71% | 14.9 | +4.3% (−1.2 to +11.7), p .010 | −0.5 (−1.8 to +1.2) |

By the rule written before the score: **too small to matter**.

- **Coming up:** a companion's return tells nothing about when this whale returns. The upper end is 0.4%.
- **Going down is open.** Whales followed in 71% of cases where their own clock said 63%, about 5 points more than after a moved companion. T-1577 had seen this cue on four of the same whales. It moved the forecast in the right direction but turned no wrong ones right.
- **What this excludes.** In made-up seas where whales answered one move in two, 95 of 100 gains were above 3.0%. For one move in three they were above 1.6%. For one in four they began at 1.0%. So whales that answer every fourth move or fewer are not excluded.
- **Could the rule see a link at all?** Yes. Adult male Cuvier's beaked whales that were [published](https://doi.org/10.1111/mms.12799) as diving in step gave **+59%** and 43 wrong forecasts fewer in a hundred (368 cases).

## A fault in our program

It cut each depth record into minutes from its own first second. So the minutes of two whales could lie up to 59 seconds apart. With all whales on one clock ([after.py](../../experiments/companion-gain/after.py)) the gain is **+1.2% (−1.0 to +3.6), p .039**, and 0.2 wrong forecasts fewer (−0.8 to +1.2). The verdict is the same. A second program, written from the text of the plan and sharing no code, gives the same 1,183 cases and +1.22% ([output](../../experiments/companion-gain/check.txt)). The same agent wrote both.

## Trying to break it

**What speaks against "too small":**

- **Whole encounters as units.** The plan redraws dates, and dates of one group resemble each other. With the 11 encounters redrawn instead, the range is −0.4 to **+8.6%**. That passes the 5% line. So the verdict holds for more days of these groups, and not surely for other groups. *(After the score.)*
- **Dominica alone:** +7.9% (−9.0 to +28.8) on 73 cases. **Bahamas alone:** +4.3% (+0.8 to +13.3) on 73 cases, p .11. Too few to say.
- **A weaker own clock.** Trained only on other encounters, the own forecast is wrong in 30 of 100 and the companion adds +8.3% (+6.8 to +9.2), p .035. In made-up seas without any link this row strayed from −7 to +5%. We do not know what the rest is.

**What supports it:**

- Moved by 10 to 30 minutes +0.8%. Within 15 minutes +0.8%, within 5 minutes +1.3%. Companions within 5 km +2.2% (−0.3 to +4.6). Every date alike +1.2%. Without the first three hours +0.9%. Without any one date +0.5 to +1.9%. Another line for deep dives, 100 or 300 m: +1.0 and +1.7% *(after the score)*.
- **Told three minutes later:** −0.6% (−1.8 to +0.6). Whatever a companion's move tells is gone by then.

- **The companion of another day at the same hour** (Gulf only) in place of the moved one: +1.7% (−1.8 to +4.9), p .005. The p is low because such companions tell nothing at all. The range still includes zero.

**With time turned round** the gain is +2.1% (−0.4 to +4.3), as large as forward. Following would leave a fifth of it or less. So the little that is there looks like whales in step, not like one that follows. With so small a gain this decides nothing.

All 19 planned rows and every date are in the [output](../../experiments/companion-gain/output.txt).

## The first minute

*After the score.* How soon a whale went after its companion, to the second, in the Gulf and off Dominica. Whales that went first are not counted.

| After the companion | It went down: followed | Moved companions | It came up: followed | Moved companions |
| --- | ---: | ---: | ---: | ---: |
| 0 to 10 s | **14** | 4.3 (1 to 8) | **11** | 4.7 (1 to 9) |
| 10 to 60 s | 24 | 21.6 | 19 | 23.0 |
| 1 to 2 min | **44** | 26.4 (18 to 36) | 30 | 27.0 |
| 2 to 5 min | 84 | 78.1 | 101 | 81.4 (64 to 97) |
| 5 to 10 min | 79 | 83.5 | 138 | 136.9 |
| Chances | 329 | | 774 | |

That whales leave together within seconds is [known](../current/left-before-click.md). The forecast here is made at the next whole minute, so it leaves out who went at once. The clocks of the Gulf tags may be off by a minute or so ([T-1669](../current/gulf-clocks.md)), which blurs this table.

## Limits

- **Few groups.** Two in the Gulf, seven dates off Dominica, two pairs in the Bahamas.
- **Two Dominica dates are missing.** The archive did not hand out the second tag of 2 March 2015 and of 12 May 2016. The first is a date on which others found strong links.
- The Gulf and Dominica records were used here often. The Bahamas pairs were not.
- A dive is called deep once it has passed 200 m, which is known two or three minutes after it began. Both forecasts were told at once.
- One simple cue. A finer one (who the companion is, how long it had been down) could do better.

## What would settle more

New groups count, not more hours of the same ones: pairs outside the Gulf with depth records for a day or longer. To look for hearing, forecast by the second in the first two minutes after a companion leaves, with sound on both whales.

## Sources

- Ladd M. Irvine, Bruce R. Mate, Daniel M. Palacios and Tomas M. Follett (2019), [Gulf of California depth tags](https://doi.org/10.5441/001/1.rj857167), CC0 ([S-GOC](../../SOURCES.md#s-goc-gulf-of-california-depth-tags)).
- Jacobs et al. and the Dominica Sperm Whale Project, [depth and posture](../../SOURCES.md#s06-depth-and-posture), CC BY 4.0.
- Trevor W. Joyce, John W. Durban, Diane E. Claridge, Charlotte A. Dunn, Holly Fearnbach, Kim M. Parsons, Russel D. Andrews and Lisa T. Ballance (2018), [Bahamas dive records](https://doi.org/10.5061/dryad.14v89), read from the [Zenodo copy](https://zenodo.org/records/4989990), CC0.
- William R. Cioffi and colleagues (2021), [zc_sync](https://github.com/williamcioffi/zc_sync), commit 82a410c, repository under GPL-3. Link only.

## Replay

Python 3.11 or newer with NumPy and SciPy. INPUTS holds the files of [inputs.sha256](../../experiments/companion-gain/inputs.sha256).

    python -I experiments/companion-gain/companion_gain.py INPUTS --score      about a minute
    python -I experiments/companion-gain/companion_gain.py INPUTS --beaked
    python -I experiments/companion-gain/after.py INPUTS                       about two minutes
    python -I experiments/companion-gain/check.py INPUTS                       20 seconds
    python -I experiments/companion-gain/companion_gain.py INPUTS --simulate 200      half an hour
