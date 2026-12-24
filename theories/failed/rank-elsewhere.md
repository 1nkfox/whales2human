# T-2593 · Do sperm whales swim side by side anywhere but at the one lander?

**We saw no clear sign of it in two other seas.** Sperm whales with GPS tags, 0.5 to 5 km apart and on the move, scored **-0.02 (-0.13 to +0.15)**, where -1 is side by side, 0 is no relation and +1 is one behind the other. By our planned rule this is "not as at the lander".

**It does not show that the two places differ, and it does not overturn the finding at the lander.** A weak lean to the side is still possible, and so is a rank that turns quickly. The lander's own number is smaller and less certain when each day counts once.

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2593](https://github.com/DenisSergeevitch/whales2human/pull/2593) · [plan, public before the score](../../experiments/rank-elsewhere/plan.md) · [output](../../experiments/rank-elsewhere/output.txt) · [replay](../../experiments/README.md#side-by-side-elsewhere). One agent did the study and another of the same model reviewed it. **No person has checked it.**

## The question

Hunting sperm whales at one seafloor lander off the United States were mostly beside their neighbours, not ahead or behind. We call that shape a rank. The finding is [Side by side](../../discoveries/side-by-side.md) by @abarsegov, and nearly all of it comes from one site.

Whales seen from a boat off the Galápagos also searched for food in ranks, about 550 m long and across their course ([Whitehead 1989](https://doi.org/10.1139/z89-303), read as abstract only). Feeding at depth they were thought to be about 40 m apart. Is there a rank among whales kilometres apart in other seas?

## What we did

We took GPS tracks of whales tagged in the Gulf of California (2007 and 2008) and the Gulf of Mexico (2013). For each pair within 0.5 to 5 km we compared two directions: the line between the whales, and the course they shared over two hours. All whales linked in one season are one group, and groups are what we count.

27 whales qualified, in 7 groups, with 559 moments on 38 days. Rule and program were public before the score.

## Result

| | Score |
| --- | ---: |
| **All groups** | **-0.024 (-0.131 to +0.152)** |
| Groups turned by chance angles | as low in 38% of tries |
| Without the largest group | +0.047 |
| Expected here if whales did as at the lander, all sites | about -0.20 |
| Expected here if whales did as at the lander, main site | about -0.29 |
| Planned limit for "not as at the lander" | whole interval above -0.21 |

A simple count leans a little to the side. The second whale was nearer to beside than to ahead or behind in 57% of 592 moments (51 to 61). At the lander it was 67% and 78% in two seasons.

| Group | Score | Days | Days below 0 | Moments |
| --- | ---: | ---: | ---: | ---: |
| Mexico, July to August 2013, one pair | **-0.206** | 17 | 13 | 207 |
| California, 3 to 10 April 2007 | -0.159 | 6 | 5 | 100 |
| California, 27 to 30 March 2007 | -0.025 | 4 | 2 | 155 |
| California, 20 to 28 April 2008 | +0.047 | 6 | 3 | 72 |
| Mexico, August 2013, one pair | +0.060 | 3 | 1 | 9 |
| California, 30 April to 1 May 2008 | +0.321 | 1 | 0 | 4 |
| California, 29 June 2008 | +0.399 | 1 | 0 | 12 |

An eighth group had no day with three moments (7 moments, -0.46). It is not scored, as planned. The tag team had already reported that three whales of the March 2007 group travelled less than 1 km apart for two days ([Irvine et al. 2017](https://doi.org/10.1002/ece3.3322)).

Two more programs, both written from the plan's text, give the same 592 moments, the same seven groups and -0.0237. The [second one](../../experiments/rank-elsewhere/check.py) is by the reviewing agent.

## Would we have seen it?

We gave made-up whales a rank of known strength at the real times of the real tags. The test weakens any rank by about a third, because whales stray and lines lag behind turns.

| Rank given to made-up whales | Score here | Found "side by side" | As high as the real whales |
| --- | ---: | ---: | ---: |
| -0.45, the lander with every pair-minute alike | -0.30 | 95% | 0 of 300 |
| -0.28, close to the lander with each day once, all sites | -0.19 | 69% | 0 of 300 |
| -0.21 | -0.14 | 42% | 6% |
| -0.15, about half of the lander with each day once | -0.09 | 24% | 20% |

So a rank like the lander's would probably have scored lower than what we saw. In sets put together from the lander's own days, weakened by a third, 0.4% scored as high. **Half of it cannot be excluded:** one in five such made-up sets scores as high as the real whales.

## The lander, counted our way

**Found after the score, and it weakens our comparison.** The plan compared us with -0.416 at the lander. That number lets every pair-minute count alike, so busy days weigh most. We average each day first. On the same footing:

| | Score | Days |
| --- | ---: | ---: |
| Lander, all sites, each day once | -0.297 (-0.542 to -0.029) | 17 |
| Lander, main site only | -0.430 (-0.659 to -0.157) | 14 |
| Lander, main site, only days with ten pair-minutes or more | -0.253 (-0.577 to +0.098) | 9 |
| Tagged whales | -0.024 (-0.131 to +0.152) | 38 |

| Lander less tagged whales | Plain | Lander first weakened by a third, as this test does |
| --- | ---: | ---: |
| All sites | -0.274 (-0.578 to +0.008) | **-0.174 (-0.416 to +0.035)** |
| Main site | -0.407 (-0.697 to -0.113) | **-0.263 (-0.500 to -0.056)** |

The right column is the fair one. **For all sites the interval includes 0, so a difference between the places is not shown.** For the main site alone it does not include 0.

**The planned limit of -0.21 came from the same unfair number.** It was meant as two thirds of a rank as at the lander. Made from the fair number for all sites, it would be -0.13, and our interval ends right there (-0.131). The planned verdict stands as written, but only just.

All lander numbers here are our rebuild from the ranges corrected in open [#2272](https://github.com/DenisSergeevitch/whales2human/pull/2272) (fault found by @GusevV1987, corrected by @abarsegov). The table lacks some minutes, so they are not the published ones.

## Tried to break it

The first four were chosen after the score ([program](../../experiments/rank-elsewhere/after.py), [output](../../experiments/rank-elsewhere/after.txt)).

- **Other weights.** Each day alike gives -0.089 (-0.169 to +0.094), each moment alike -0.094 (-0.173 to +0.053), each group alike +0.062 (-0.088 to +0.222). With an interval made for so few groups (Student's t) the planned score reaches down to -0.205, which only just clears our limit. With each day or each moment alike it reaches -0.252 and -0.231, and does not.
- **Other limits.** Of ten changes, none turns the answer into a yes. Five leave it at "not as at the lander" and five make it undecided. Four of those five have far fewer days. The fifth also counts days with one or two moments and gives -0.146 (-0.253 to +0.018).
- **Shorter courses look more like a rank.** The lander took the course over five minutes, we over two hours. The rows nearest to the lander's way lean most to the side:

  | Course over | Score | Groups | Days |
  | --- | ---: | ---: | ---: |
  | half an hour | -0.359 (-0.430 to -0.258), p .087 | 2 | 3 |
  | one hour | -0.128 (-0.288 to +0.070), p .131 | 5 | 19 |
  | two hours, as planned | -0.024 (-0.131 to +0.152) | 7 | 38 |
  | four hours | -0.051 (-0.132 to +0.098) | 5 | 34 |

  Two groups and three days cannot decide anything. On the same 223 moments the step is small: -0.10, -0.09, -0.03 and +0.04. A rank that turns quickly could be partly lost over two hours, though we still found one in made-up whales whose course changed every two hours (94% for a rank of -0.45).
- **The pair of 2013** leans to the side in both halves of its 17 days (-0.21 and -0.20). Random signs of its days do that in 2%. We looked at it because it was the lowest large group, so it is a lead, not a finding.
- **Planned rows.** None of the splits by distance, speed, sea, satellites, depth or time after tagging shows a clear rank. Whales faster than 0.8 m/s come nearest: -0.134 (-0.230 to +0.007). Hunting whales, by their depth tags, score -0.008 (-0.121 to +0.215), but this row holds California only, and in three moments of ten only one whale of the pair had a depth record. One of six rows that take the pair's course from another hour stands out (6 hours later, -0.143, p .014). Among so many rows we make nothing of it.

## Can drift look like a rank?

**Under some conditions it can.** Two whales that swim equally fast on slightly different courses drift apart to the sides, seldom forward or back. We made up whales that keep no place in the group, whose courses wander by 15 degrees. How often they pass as "side by side" depends on two more settings ([program](../../experiments/rank-elsewhere/check_attack.py), [output](../../experiments/rank-elsewhere/check_attack.txt)):

| Speeds wander by | Drawn back to the group within | Group's course lasts | Score | Pass as "side by side" |
| ---: | --- | --- | ---: | ---: |
| 0.03 m/s | 6 hours | 6 hours | -0.26 | 86% |
| 0.03 m/s | 24 hours | 6 hours | -0.07 | 12% |
| 0.03 m/s | never | 6 hours | -0.08 | 8% |
| 0.03 m/s | never | 2 days | -0.22 | 33% |
| 0.1 m/s | 6 hours | 6 hours | -0.13 | 37% |
| 0.2 m/s | 6 hours | 6 hours | 0.00 | 2% |

The first and last rows have 300 trials, the others 100. The real tagged whales differ in speed as much as in course (0.24 m/s along the course and 0.24 across), so the first row does not describe them. We do not know the lander's whales well enough to say which row does.

The plan had a row for this: how one whale moves as seen from the other. It gave -0.091 (-0.239 to +0.058), and we had said that above -0.2 drift alone does not make a rank. As there is no clear rank, this matters little.

## What this cannot show

- Seven groups in two seas are few, and they are not a sample of the species.
- There is no sound. We do not know that the whales were clicking, and most of their company had no tag.
- Nothing closer than 0.5 km counts, so the ranks seen from boats are not tested.
- Tag clocks could be a few minutes off. In made-up whales 10 minutes cost a rank of -0.45 a little (found in 85%).
- The same tags were used for other questions in #1929, #1931, #2496 and #2551. Where a whale is relative to the course was not scored before.

## Corrected after the review, 24 December 2026

The score and the planned verdict did not change. The first version of this page

- expected -0.30 here for a rank as at the lander and called it found in 95%. That came from the unfair number. It is about -0.20 and 69% for all sites, each day once;
- called a rank half as strong "unlikely". It cannot be excluded;
- said the whales were "about as often beside each other as ahead or behind". It was 57% beside;
- said of the drifting made-up whales that they "did only this". They were also drawn back to the group within 6 hours, and the 86% depends on that. The plan does not mention it either;
- left out the weakening by a third in the differences, the rows with shorter courses and the row with each moment alike.

## Next

The lander is the place to ask whether anybody keeps a place: does the motion of one whale as seen from the other lie across the course (drift may be enough), or not? And count each day once. In other seas it needs more groups with several tags, a position every 10 to 20 minutes, and sound.

Data: Ladd M. Irvine, Bruce R. Mate, Daniel M. Palacios, Tomas M. Follett and Martha H. Winsor, [Gulf of California](https://doi.org/10.5441/001/1.rj857167) (without M. H. Winsor) and [Gulf of Mexico](https://doi.org/10.5441/001/1.44cb3946), Movebank, CC0. [Sources](../../SOURCES.md#s2593g-gulf-of-mexico-satellite-tags).
