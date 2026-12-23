# T-1908 · Does a searching sperm whale click at another pace when it is belly up, or on one side?

**The planned vote for belly up passed, but stricter comparisons do not confirm it. Left and right are alike.** With the belly up the gap between clicks was 6% shorter (3 to 9%, p = .001) in the planned fit. When windows of the same dive, tilt and depth are set side by side, it is 1.4% shorter (from 3.8% shorter to 1.0% longer, p = .27). A second program does not see it either. We claim no effect, and **why the two ways differ is open.** Lying on the left or on the right side makes no difference: 0.6% (−3.4 to +1.5).

2026-12-23 · planned vote passed, not confirmed · @boris-timofeenko · [#1908](https://github.com/DenisSergeevitch/whales2human/pull/1908) · [Plan, power and programs](../../experiments/belly-up/plan.md) in [3883bf6](https://github.com/boris-timofeenko/whales2human/commit/3883bf67eb4301832813e5faf0a3fd060c327aa9), before any gap was set beside this posture · [Output](../../experiments/belly-up/results/)

## Why ask

Hunting sperm whales roll a good deal. The click leaves along the nose, but the echo comes back to the lower jaw, and the sound is made on one side of the head. So a turn round the long axis could change what the whale hears. The gap between clicks waits for the echo and tells how far the whale listens.

## Result

Search phase of 22 tags off Dominica, 7,748 windows of 10 s, belly up in 35% of them.

| Gap between clicks | Difference | Tags | Two-sided p, limit .025 |
| --- | ---: | ---: | ---: |
| **Vote 1.** Back up against belly up | +6.0% (+3.2 to +9.3) | 16 of 22 longer | .001 |
| **Vote 2.** Right side up against left side up | −0.6% (−3.4 to +1.5) | 10 of 22 | .43 |
| Second program, neighbouring stretches: back against belly | +1.5%, 35 dives | 12 of 17 | .54 |
| Second program: side against side | +0.1% | 8 of 16 | .94 |
| **Like with like:** belly up against back up | −1.4% (−3.8 to +1.0) | 8 of 21 longer | .27 |

A difference of 4% would have been found by the votes in 90 and 100% of made-up sets.

## Why we do not claim the first vote

The first version of this page said that the vote hangs on a straight line laid through the tilt of the nose. **That was wrong,** as @DenisSergeevitch showed in review. With the tilt in free steps the vote stays (`flex.py`):

| Back up against belly up | Difference | Tags | p |
| --- | ---: | ---: | ---: |
| Planned fit | +6.0% (+3.2 to +9.3) | 16 of 22 | .001 |
| Tilt in steps of 5 degrees | +5.7% (+2.9 to +8.9) | 18 of 22 | .0004 |
| Tilt in steps of 10 degrees, depth in steps of 50 m | +4.3% (+2.2 to +6.4) | 15 of 22 | .0009 |
| Nose within 20 degrees of level | +5.3% (+2.9 to +7.9) | 17 of 21 | .0004 |
| *Only windows clearly on the back or belly, a plain difference:* | | | |
| Tilt in steps of 5 degrees | +2.5% (+0.6 to +4.2) | 17 of 22 | .012 |
| The same, each dive with its own steps of 10 degrees | +1.9% (−0.1 to +4.2) | 14 of 22 | .08 |
| The same, each dive with its own steps of 5 degrees | +1.5% (−1.2 to +4.4) | 12 of 21 | .27 |

- The upper rows give a slope stretched from fully belly up to fully back up, and windows on a side count in it. The lower rows compare clear windows. So part of the way from 6% to 2% is the measure.
- The closer the comparison is kept within one dive, the smaller the difference and the fewer the windows. Matching keeps 939 of 1,908 windows with the belly up. Its interval still allows a modest effect in the planned direction. So it fails to confirm the vote and does not refute it.
- Tilt and posture are tangled: the nose moves the gap by 9% from level to straight up, and whales are belly up when it points down. Without the tilt in the fit the sign turns round (−1.6%, p = .08).

## What it means

- The whale searches at the same pace on its left and on its right side. That fits the way sperm whales take the sides in turn, and it speaks against one side serving the sonar better.
- For belly up all comparisons that take out the tilt lean the same way, from 0.7 to 6% shorter. No ceiling can be given: the planned interval reaches 9%.
- A small lead: on either side the gap is 2% shorter than with the back up, on 18 of 22 tags, in every way of matching (p = .001 or less). Whales on a side are often turning, and turning goes with faster clicks ([#1894](https://github.com/DenisSergeevitch/whales2human/pull/1894)). It was not planned.

## Limits

- Windows near a buzz are left out, so nothing is said about the chase itself.
- All tags are from Dominica and have served other questions here.

## What to preserve

- Set like beside like where two causes are tangled, and look at the plain means first. When the fit and the matching part, test the reason before naming it. We named the straight line and had not tried steps.
- The tilt of the nose is a strong cause of the click gap. Take it into account in any work on search clicks.

## Credit

Click times: **Tiago A. Marques and colleagues**, [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales). Posture: [S06](../../SOURCES.md#s06-depth-and-posture), with the Dominica Sperm Whale Project. An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
