# T-2177 · A whale that calls on the way down goes down more slowly afterwards, on Azores whales

**The forecast failed clearly. After a coda of their own in the first 200 m, the whales covered the next stretch at the same speed as on their silent descents: 0.5% slower on average, 9 of 17 slower, one-sided p .44.** Off Dominica the same rule had given 27 of 31 slower, by 13%. No progress check moves.

The question was about the caller's own next move: does a call at the start of a descent tell that the whale will go down more slowly from 200 to 500 m? The rule came from 21 tags off Dominica. The test used seven whales tagged in the Azores in August 2010: dives and codas of the wearer from a drawing in a thesis ([S300Z](../../SOURCES.md#s300z-azores-overlap-and-short-depth-bins), Oliveira 2014, Figure III.2), speeds from the clicks of the same tags ([S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)). The [plan](../../experiments/coda-then-slower/plan.md) with all rules was [public](https://github.com/DenisSergeevitch/whales2human/commit/0a743d3281e9590bca36c07c77a6d11a9a210bcb) before any coda was set beside the speed of its own descent.

## Result

Each descent with a coda is compared with the nearest silent descents of the same whale before and after it. The chance comes from dealing the codas to the descents of a whale in every possible way.

| | Descents with a coda | Slower | Mean change | Expected | One-sided p |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Azores, as planned** | **17** | **9** | **−0.5%** | 0.0 | **.44** |
| Same, codas only moved along the list | 17 | 9 | −0.5% | 0.0 | .45 |
| Same, [second program](../../experiments/coda-then-slower/second.txt) from the text of the plan | 17 | 9 | −0.5% | 0.0 | .44 |
| Only 211b | 5 | 3 | −1.3% | +0.6 | .40 |
| Only 222b | 5 | 1 | +1.7% | −0.6 | .75 |
| Only 226a | 3 | 2 | −0.4% | +0.2 | .42 |
| Only 228a | 4 | 3 | −2.4% | −0.2 | .39 |
| Coda above 300 m, speed 300 to 500 m | 18 | 13 | −3.2% | −0.8 | .26 |
| Other depths and spans (5) | 16 to 18 | | −3.3% to +0.4% | | .24 to .66 |
| *Dominica, where the rule was made* | *31* | *27* | *−13.2%* | *−0.3* | *.00002* |

The plan asked for .0167, because this was the third question on the same drawing. No date left out, no other depth and no single whale comes near it ([all numbers](../../experiments/coda-then-slower/score.txt)).

## What this shows and what it does not

- **The Dominica rule does not travel as it stands.** By the plan, a slowing of 15% would have been found in 80% of trials and one of 12% in 58%. A slowing as large as off Dominica is therefore unlikely on these whales. One of 7% would have been missed three times in four.
- **The likely reason was visible in the plan.** Off Dominica nearly all of the slowing sat in descents where the tag also heard another whale: 18 of 20, 13.5% slower. With an own coda and nobody heard it was 4 of 6 and 3.6%, no more than accident gives. So the slow descent may go with company, and the call too. The Azores drawing does not show who else was there, so this stays a guess.
- Whales, sea, year and the way of marking codas all differ. We cannot say which of these matters.
- Only four whales call in the test, on four dates.
- These descents have now been used for three questions of ours. The other two, on [codas at the surface](https://github.com/DenisSergeevitch/whales2human/pull/2139) and on [the start of the hunt](https://github.com/DenisSergeevitch/whales2human/pull/2152), missed as well. We will not ask a fourth one about calls and dives on this drawing.

**Next:** two tags on whales that dive together. Then descents in company with and without a coda can be compared. The idea that company slows the whale fails if descents beside another whale are as fast as lone ones.
