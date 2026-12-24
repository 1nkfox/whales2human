# T-2597 · Does a quick call mean "I am going down"? One call stays rare in a family that stays up, but the half-second rule does not reach the surface

**A sperm whale family that stayed up for hours hardly ever made the quick five-click call that others make on the way down: 25 of 2,326 calls (1.1%, 0.6 to 1.7%). That fits what the tags had said (1.4% when whales are not going down).** It is a first check on another year, another recorder and another team's marks. It is one day, and low days are not rare, so the finding is only a little firmer.

**The wider rule of [W02](../../discoveries/dive.md), any call whose first five clicks take less than half a second, is no sign of a dive for somebody who only hears it.** The same family made 178 such calls with nobody leaving to feed (7.7%). On the tags too, 66 of 396 calls made near the surface start that way (17%), and after 57 of the 66 no long dive began within five minutes. W02 was counted only for callers already deeper than 10 m, and nobody had said how much hangs on that.

2026-12-24 · planned test on one new encounter · @NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2597](https://github.com/DenisSergeevitch/whales2human/pull/2597) · [Plan, public before the score](https://github.com/NikitaZhidkov/whales2human/blob/11e32a5704d18677543255fe30264c999f55025e/experiments/fast-call-surface/plan.md) · [Score](../../experiments/fast-call-surface/birth.txt) · [Checks after the score](../../experiments/fast-call-surface/after.txt)

## Why ask

Sperm whales talk in codas, short groups of clicks. The best-known link here between a call and what its caller does next is W02: after a quick start the caller stayed below 10 m for 20 minutes or more on 19 of 20 trips, after a slower one on 2 of 25. [T-1947](way-down.md) found that this is mostly one call, `5R1`, five quick even clicks, made "almost only while they dive". Every page on this uses the same tags of 2014 to 2016.

There was another way to get these numbers. The tables of the tags [leave out most calls made at the surface](deaf-surface.md). If whales make quick calls up there as well, the link shows where we looked and not what the call tells.

So we went to a family that is known to stay up. On 8 July 2023 the eleven whales of unit A gathered around a birth ([S05](../../SOURCES.md#s05-birth-encounter)). By the [paper](https://doi.org/10.1038/s41598-025-27438-3) the first of them left to feed at depth almost two hours after it. A boat recorded their calls, and a program of the University of Haifa marked them.

## Result

First we rebuilt the published numbers from the raw tables with our own program: 19 and 1, 2 and 23 for W02, and 196 calls of `5R1`, 98% on the way down.

| Share of calls with five clicks or more | Quick even five (like `5R1`) | Quick start (W02) |
| --- | ---: | ---: |
| Tags, going down | 56% of 371 | 74% of 371 |
| Tags, not going down, below 10 m | 0.6% of 483 | 1.2% of 483 |
| Tags, not going down, 10 m or shallower | 2.3% of 396 | 17% of 396 |
| Tags, all calls together | 18% of 1,250 | 28% of 1,250 |
| **Birth, before the first feeding dive** | **1.1% of 2,326** (0.6 to 1.7%) | **7.7% of 2,326** (5.1 to 10.5%) |
| Birth, calls with no other call close by | 1.3% of 837 (0.5 to 2.1%) | 7.8% of 837 (5.4 to 10.4%) |
| **Verdict by the plan, line at 5%** | **BELOW** | **ABOVE**, by a hair |

If the call goes with the dive, the first column should be near 1.4%. If it is a call like others that the tag tables miss at the surface, it should be near 18%. On made-up births the plan told these apart in 84% and 100% of tries, and faults in the marks never made a false "above".

**The family knows the call.** Unit A made it in 14% of 276 calls recorded from boats on other days (12 of 190 in 2005 to 2010, 27 of 86 in March 2023).

## How firm is each half?

**The quick even five.**

- **It is not thinned out by the many other calls of that day.** Counted by the minute, the family made 0.26 quick fives before the first feeding dive, 0.73 after it, and 4.15 in the short recordings of March 2023.
- **Nothing in the rule carries it.** With lines from 0.4 to 0.55 s and three limits of evenness the share is 0.6 to 2.6%. No recording is above 4.0% (7 of 173).
- **But one day is one day.** Of the 11 other boat days of unit A with ten calls or more, 4 have a share as low as the birth. Nobody wrote down whether the whales were up or diving then. Of 14 days with tags, on which whales did dive, one is as low. Nobody makes the call on that one. Our made-up births gave every day the same share, so 84% and 100% are too rosy. We noticed this after the score.
- **The rise after the first feeding dive is not shown.** 2.4% of 1,891 calls against 1.1%, but the recordings differ so much that dealing them anew gives as much in 13% of tries.
- **We do not know how many quick fives the program of Haifa misses.** It found 46 later on the same day, so it can find them.

**The quick start.**

- **The verdict at the birth is thin.** With other random draws of the same test it holds in 92% of 40. With pieces of ten minutes instead of five the range begins at 4.2 to 4.7%. In the five recordings that [T-237](../failed/newborn-contact.md) had not touched it is 4.9% (2.9 to 7.5%). We had expected this yes, because T-237 had printed 14 such starts.
- **Nearly half are very long calls.** 82 of the 178 have more than ten clicks. Without these the share is 4.3%.
- **The tags say it more firmly.** There 66 of 396 calls near the surface start quickly, on 7 tags. We knew this before the plan. A stay of 20 minutes below 10 m began within five minutes after 9 of the 66, all nine on the tag of ATWOOD, and after 25 of 330 slower ones.
- A listener on the tags who did not know the depth would be right about "going down" after 79% of quick starts, and after 95% of quick even fives. Both are too high for real life, because the tables miss calls at the surface.

## What should change

- **T-1947:** "almost only while they dive" now has support from one more year and team, on one day.
- **README, row "Five clicks and a long dive".** The row never says that it holds only for callers already below 10 m. We propose to add: *"This was counted for callers already deeper than 10 m. Near the surface the same quick start is common without a long dive: 66 of 396 calls on the tags, and 178 of 2,326 at a birth where the family stayed up ([T-2597](theories/current/quick-call-at-surface.md))."* The counts 19 of 20, 2 of 25 and 9 of 9 stay as they are. The progress bar does not move.

## What this does not show

- That a quick five announces a dive, or that another whale takes it so. The caller's own way down foretells the long stay as well as the call does.
- Whether the call or the party goes with the dive. We wanted to compare two tagged companions of whom only one goes down. On the four pairs of tags with a shared clock, the companion was going down as well in 178 of 187 calls made on the way down ([pairs.txt](../../experiments/fast-call-surface/pairs.txt)). The other 9 come from two dates. So it cannot be tested on these tags.
- Anything about callers below 10 m at the birth. Their depth is not known, and whales dived under the mother. We rely on the paper that nobody fed at depth before 13:39.

## Next test

Tags of any year with calls listed at the surface. The claim of T-1947 fails if whales not going down make quick even fives in more than 5% of their calls, by days, on at least six days. A second day with a family known to stay up would help most.

## Replay

Python 3 with NumPy, SciPy and xlrd. `IN` is a folder with the files named in [data.sha256](../../experiments/fast-call-surface/data.sha256).

```sh
D=experiments/fast-call-surface
python3 -I $D/tags.py $IN/dswp-2014-2016-retagged-maor-2025.csv $IN/sperm-whale-dialogues.csv $IN/depth    # tags.txt, 5 s
python3 -I $D/made_up.py $IN/Haifa_annotations.csv $IN/dswp-2014-2016-retagged-maor-2025.csv 400          # made_up.txt, 2 min
python3 -I $D/birth.py $IN/Haifa_annotations.csv $IN/DominicaCodas.csv $IN/remote                        # birth.txt, the score
python3 -I $D/after.py $IN/Haifa_annotations.csv $IN/DominicaCodas.csv $IN/remote $IN/dswp-2014-2016-retagged-maor-2025.csv
awk -F, -f $D/recount.awk $IN/Haifa_annotations.csv                                                      # a second count, the same numbers
```

Three of 5,731 rows are left out because a gap is missing in the middle. The recordings 287 to 289 have no vote, because they may lie on either side of the first feeding dive: 20 quick even fives and 53 quick starts in 968 calls.

Calls and marks: Aluma, Baron, Barrett, Baumgartner, Beguš and colleagues, Project CETI, the Dominica Sperm Whale Project and the University of Haifa (S05, [S62R](../../SOURCES.md#s62r-remote-codas), [S120](../../SOURCES.md#s120-dominica-pulse-intervals)), Sharma, Gero and colleagues ([S01](../../SOURCES.md#s01-dominica-dialogues)), [S19A](../../SOURCES.md#s19a-retagged-deployment). Depth: Jacobs and colleagues ([S06](../../SOURCES.md#s06-depth-and-posture)).
