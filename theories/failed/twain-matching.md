# T-2689 · The humpback Twain matched the timing of the calls played to her

**Not shown.** When the people waited longer before playing a call, Twain did not then wait longer before answering (correlation −0.17, p = .78; a whale that follows would give about +0.70). That she followed them closely *throughout* the session is excluded.

**The narrower claim of the paper, matching in the first phase, cannot be settled on this session.** There the people nearly always waited 8 to 12 seconds, and her answers mostly took about as long. A whale that copies them and a whale with a habit of her own look almost the same.

**The opposite may be true, but we found this only by looking on.** In the 24 exchanges where the people's wait began at a call of hers, a longer wait was followed by a *quicker* call (−0.77). That is what a whale calling on a beat of her own would do. The planned test over all 27 exchanges does not say so.

This does not show that Twain ignored the calls. She stayed within about 100 m for the 20 minutes, and the authors recorded no such call in the 20 minutes before or after.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code, not checked by a person · [#2689](https://github.com/DenisSergeevitch/whales2human/pull/2689) · 24 December 2026 · [plan, public before the score](../../experiments/twain-matching/plan.md) · [output](../../experiments/twain-matching/output.txt) · [later checks](../../experiments/twain-matching/after.txt) · [replay](#replay)

**Exploratory.** To rebuild the paper's number we had to read all 27 pairs, so we had seen them before we fixed the rule. There is one whale, one day and no second session.

## The claim

On 19 August 2021 [McCowan and others (2023)](https://doi.org/10.7717/peerj.16349) played one recorded humpback contact call 38 times from a boat off Alaska. A female known as Twain called 36 times. The first three calls were played at random times, the rest were "dynamically adjusted based upon the calling behavior of the whale".

Each exchange has two silences: the one **before** a played call, which the people set, and the one **after** it, which Twain sets. The paper calls them a match if the smaller is at least 41% of the two together.

| | Matches | Published | Rebuilt here |
| --- | ---: | ---: | ---: |
| Phase 1, "engagement" | 9 of 14 | | |
| Phase 2, "agitation" | 2 of 13 | | |
| Odds ratio | | 9.9, p = .016 | **9.9, p = .016** |

The paper reads this as more "vocal synchrony" in phase 1. The team's [web page](https://bmccowanlab.com/current-research/humpback-whale-research) goes further: "Throughout the 20-minute exchange, Twain consistently matched the interval variations between each playback call."

**What the authors and reviewers said themselves.** The paper calls its results preliminary, names the "clear limitation in sample size given an event of 1", and compares both directions (people to whale, whale to people) without finding a difference. Its shuffled control was made for another result, not for the matching. A reviewer, Vlad Demartsev, [warned](https://peerj.com/articles/16349/reviews/) that shorter silences alone "could lead to closer matches without the involvement of any coordination mechanism". We tested that warning.

## Result

| Exchanges | n | Does she wait longer after a longer wait? | p for "yes" | p for "the opposite" |
| --- | ---: | ---: | ---: | ---: |
| **All, planned** | 27 | **−0.17** | **.78** | .22 |
| Phase 1 alone | 14 | +0.45 | .057 | .94 |
| Phase 2 alone | 13 | −0.45 | .93 | .07 |
| Without the three pairs whose first silence began at a played call | 24 | −0.77 | 1.0 | .0001 |
| All answered calls from the authors' timeline | 30 | −0.11 | .73 | .27 |

The number is a correlation of the two silences (logarithms), after taking out the average of each phase, a steady drift in it, and Twain's delay before. p comes from shuffling her delays inside each phase. Only the first row decides.

**How many matches does chance give?** We kept her delays and the people's, and only shuffled which went with which.

| | Matches found | After shuffling |
| --- | ---: | ---: |
| Phase 1 | 9 of 14 | 7.2 on average, 5 to 10 in 95% |
| Phase 2 | 2 of 13 | 4.1 on average, 1 to 7 in 95% |

So about seven of the nine matches of phase 1 need no link at all. The odds ratio is 2.2 in the middle of the shuffles and reaches 9.9 in 4% of them. It is that high mainly because phase 2 has *fewer* matches than chance, not because phase 1 has clearly more.

## How good is the test?

On made-up sessions, 2,000 for each row:

| Made-up whale | Our rule says "matched" |
| --- | ---: |
| Answers after a delay of her own | 3% |
| The same, drifting slowly | 4% |
| Follows every answer, as closely as published for phase 1 | 98% |
| Follows only one answer in three | 21% |
| Follows only in phase 1 | 16% |
| Follows in phase 1, tested on phase 1 alone | 62% |

A whale that follows now and then, or only at the start, would be missed. In whole made-up sessions with no link, the paper's own test gave p below .05 in 10 to 19%, if her delays become more uneven in phase 2, as they did.

## Attempts to break it

All chosen after the score, except the rows above.

- **A second reckoning** by regression gives the same −0.17.
- **No single pair changes the verdict.** Leaving out one at a time gives −0.41 to +0.11, always "not shown".
- **Phase 1 leans on its first pair** (26 s and 37 s). The 26 s lie between two played calls, before Twain had called at all. Without it phase 1 goes from a positive link to −0.46.
- **The "opposite" leans on leaving out three pairs.** The reason is sensible: only in the other 24 does the people's wait start at her call. But we did not plan it as a verdict. If we keep two of the three and count from her own last call, the value is −0.32 (p = .11).
- **An own beat explains the −0.77 only if it is very steady.** Made-up whales with a beat that varies by about 15% reach it in 14% of cases, by 25% in 1%. Something else may add to it.
- **Do the people follow her?** Her delay and their next wait: +0.36, p = .07, 24 pairs. Not shown by this number, though they say they adjusted to her.

## What stands in the paper

We did not test these: that she stayed near the boat; that no such calls were recorded before or after; that her calls came faster in phase 1; the behaviour noted by observers who did not know when calls were played; and the advice on playing sounds. [T-1527](https://github.com/DenisSergeevitch/whales2human/pull/1527) looks at the same session in another way: how many calls fall within 5, 10 or 15 s of each other, in both directions. It leaves the matching aside.

## Limits

- The times are the authors' marks, in whole seconds. We did not check them by ear.
- The table with their own values needs a login on Dryad, and we did not read it. We used the numbers printed in Fig. 4C and the timeline on Zenodo.
- The authors take all calls to be Twain's. No other whale was seen within 200 m.
- The authors were not asked.

## What a session would need

**Let lots set the wait, not the ear.** A whale can only be seen to follow waits that vary.

| Wait before each played call | Exchanges for an 80% chance, if she follows every answer | If she follows one answer in three |
| --- | ---: | ---: |
| Drawn by lot from 5 to 40 s | **12 or fewer** (12 is the least we tried) | about 100 |
| Steady, about 10 s, as in phase 1 | a little over 40 | more than 150 |

[Worked out](../../experiments/twain-matching/need.txt) on made-up sessions with one whale. For a statement about a species, many whales are needed, not many exchanges.

## What follows for sperm whales

Nothing about whether they answer or match. It is a rule for method. If people one day play codas to sperm whales, a person who waits for the whale and then plays will produce "matches" by habit alone. The wait should be drawn by lot, written down, and varied widely. [T-2663](https://github.com/DenisSergeevitch/whales2human/pull/2663) works out how many whales and days a test with single played codas needs. This page adds what a test of *timing* needs. The same caution holds for two whales that call in turn: silences of similar length are not yet a sign that one listens to the other. [This project does not authorize](../../AGENTS.md) playing sounds to animals.

## Replay

Python 3.10 or later with numpy (we used 2.5.5), and `pdftotext` from Poppler. Get `TimelineOfInteraction.pdf` from [Zenodo 8247515](https://doi.org/10.5281/zenodo.8247515) (CC BY 4.0; the program checks its SHA-256). The 27 pairs of Fig. 4C (CC BY 4.0) are in the program.

```sh
python3 -I experiments/twain-matching/twain.py rebuild TimelineOfInteraction.pdf   # rebuild.txt
python3 -I experiments/twain-matching/twain.py madeup                              # made-up.txt, 15 s
python3 -I experiments/twain-matching/twain.py score TimelineOfInteraction.pdf     # output.txt, 5 s
python3 -I experiments/twain-matching/twain.py need                                # need.txt, 30 s
python3 -I experiments/twain-matching/after.py TimelineOfInteraction.pdf           # after.txt
```
