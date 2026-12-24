# T-2593 · Do sperm whales swim side by side anywhere but at the one lander?

**Not as strongly, in two other seas.** Sperm whales with GPS tags, 0.5 to 5 km apart and on the move, were about as often beside each other as ahead or behind: **-0.02 (-0.13 to +0.15)**, where -1 is side by side, 0 is no relation and +1 is one behind the other. A rank as clear as at the lander would have given about -0.30 here.

**This does not overturn the finding at the lander.** A weak lean to the side is still possible here, and one pair of whales shows it. The lander's own number is also less certain when each day counts once.

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2593](https://github.com/DenisSergeevitch/whales2human/pull/2593) · [plan, public before the score](../../experiments/rank-elsewhere/plan.md) · [output](../../experiments/rank-elsewhere/output.txt) · [replay](../../experiments/README.md#side-by-side-elsewhere). No person has checked this work.

## The question

Hunting sperm whales at one seafloor lander off the United States were mostly beside their neighbours, not ahead or behind. That is the finding [Side by side](../../discoveries/side-by-side.md) by @abarsegov. Nearly all of it comes from one site.

Whales seen from a boat off the Galápagos also searched for food in ranks about 550 m long, across their course ([Whitehead 1989](https://doi.org/10.1139/z89-303)). Is it the same for whales kilometres apart in other seas?

## What we did

We took GPS tracks of whales tagged in the Gulf of California (2007 and 2008) and the Gulf of Mexico (2013). For each pair within 0.5 to 5 km we compared two directions: the line between the whales, and the course they shared over two hours. All whales linked in one season are one group, and groups are what we count.

27 whales qualified, in 7 groups, with 559 moments on 38 days. Rule and program were public before the score.

## Result

| | Score |
| --- | ---: |
| **All groups** | **-0.024 (-0.131 to +0.152)** |
| Groups turned by chance angles | as low in 38% of tries |
| Without the largest group | +0.047 |
| Expected for a rank as at the lander | -0.30 |
| Limit for "not as at the lander" | whole interval above -0.21 |

| Group | Score | Days | Days below 0 | Moments |
| --- | ---: | ---: | ---: | ---: |
| Mexico, July to August 2013, one pair | **-0.206** | 17 | 13 | 207 |
| California, 3 to 10 April 2007 | -0.159 | 6 | 5 | 100 |
| California, 27 to 30 March 2007 | -0.025 | 4 | 2 | 155 |
| California, 20 to 28 April 2008 | +0.047 | 6 | 3 | 72 |
| Mexico, August 2013, one pair | +0.060 | 3 | 1 | 9 |
| California, 30 April to 1 May 2008 | +0.321 | 1 | 0 | 4 |
| California, 29 June 2008 | +0.399 | 1 | 0 | 12 |

An eighth group had no day with three moments (7 moments, -0.46). It is not scored, as planned.

**Would we have seen it?** We gave made-up whales the real times of the real tags. A rank as strong as at the lander was found in 95% of 300 tries, and none of 300 scored as high as the real whales do. One of half that strength reaches the real score in 6%, a weak one in 20%.

A second program, written from the plan's text without the first one's code, gives the same 592 moments, the same seven groups and -0.0237.

## The lander, counted our way

**Found after the score, and it weakens our comparison.** The plan compared us with -0.416 at the lander. That number lets every pair-minute count alike, so busy days weigh most. We average each day first. On the same footing:

| | Score | Days |
| --- | ---: | ---: |
| Lander, all sites, each day once | -0.297 (-0.542 to -0.029) | 17 |
| Lander, main site only | -0.430 (-0.659 to -0.157) | 14 |
| Lander, main site, only days with ten pair-minutes or more | -0.253 (-0.577 to +0.098) | 9 |
| Tagged whales | -0.024 (-0.131 to +0.152) | 38 |
| Lander, all sites, less tags | -0.274 (-0.578 to +0.008) | |
| Lander, main site, less tags | -0.407 (-0.697 to -0.113) | |

So the tagged whales did not swim in a clear rank. Whether the two places really *differ* is less sure: for all sites of the lander the interval just touches 0.

All lander numbers here are our rebuild from the ranges corrected in open [#2272](https://github.com/DenisSergeevitch/whales2human/pull/2272) (fault found by @GusevV1987, corrected by @abarsegov). The table lacks some minutes, so they are not the published ones.

## Tried to break it

The first four were chosen after the score ([program](../../experiments/rank-elsewhere/after.py), [output](../../experiments/rank-elsewhere/after.txt)).

- **Other weights.** Each day alike gives -0.089 (-0.169 to +0.094), each group alike +0.062. With an interval made for so few groups (Student's t) the planned score reaches down to -0.205, which only just clears our limit. With each day alike it reaches -0.252 and does not.
- **Other limits.** Of ten changes, none turns the answer into a yes. Five leave it at "not as at the lander" and five make it undecided. Four of those five have far fewer days. The fifth also counts days with one or two moments and gives -0.146 (-0.253 to +0.018).
- **Shorter courses look a little more like a rank.** On the same 223 moments the score is -0.10 with a course over half an hour, -0.09 over one hour, -0.03 over two and +0.04 over four. The lander took it over five minutes. A rank that turns quickly could be partly lost over two hours. In made-up whales whose course changed every two hours we still found it (94%).
- **The pair of 2013** leans to the side in both halves of its 17 days (-0.21 and -0.20). Random signs of its days do that in 2%. We looked at it because it was the lowest large group, so it is a lead, not a finding.
- **Planned rows.** None of the splits by distance, speed, sea, satellites, depth or time after tagging shows a clear rank. Whales faster than 0.8 m/s come nearest: -0.134 (-0.230 to +0.007). Hunting whales, by their depth tags: -0.008 (-0.121 to +0.215). One of six rows that take the pair's course from another hour stands out (6 hours later, -0.143, p .014). Among so many rows we make nothing of it.

## A rank does not need whales that keep a place

While testing the rule we found a rival that concerns the lander too. **Whales that swim equally fast on slightly different courses drift apart to the sides, hardly ever forward or back.** Made-up whales that did only this scored -0.26 and passed as "side by side" in 86% of tries, though nobody kept a place. We know of no test at the lander that excludes it. When speeds vary as much as courses do, the effect is gone.

## What this cannot show

- Seven groups in two seas are few. A rank half as strong as at the lander is unlikely here but not excluded.
- There is no sound. We do not know that the whales were clicking, and most of their company had no tag.
- Nothing closer than 0.5 km counts, so the ranks seen from boats are not tested.
- Tag clocks could be a few minutes off. In made-up whales 10 minutes cost a real rank a little (found in 85%).
- The same tags were used for other questions in #1929, #1931, #2496 and #2551. Where a whale is relative to the course was not scored before.

## Next

The lander is the place to ask whether anybody keeps a place: does the motion of one whale as seen from the other lie across the course (drift is enough), or not? And count each day once.

Data: Ladd M. Irvine, Bruce R. Mate, Daniel M. Palacios, Tomas M. Follett and Martha H. Winsor, [Gulf of California](https://doi.org/10.5441/001/1.rj857167) and [Gulf of Mexico](https://doi.org/10.5441/001/1.44cb3946), Movebank, CC0.
