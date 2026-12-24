# T-2686 · Two male sperm whales can be told apart by the pulses in their clicks, checked by where the clicks came from

**Two males click at once off northern Norway. The spacing of the pulses in the clicks tells which of them we hear: at hydrophones kilometres away in 851 of 922 cases (92%, chance 50%), and one to three minutes later in 2,078 of 2,473 (84%). His pace gets 59%, his loudness 58%.** All rules were public before any voice or direction of the 38 test nights was measured.

**It holds for two males that can be read and differ by .1 ms or more, for up to three minutes.** 38% of the trains of clicks can be read. These are hunting clicks, not codas, and three nights give most of the cases.
In the Atlantic, where another person had measured the spacing, a first look finds the right whale again in 40 of 48 (83%), on 8 encounters. His pace does so in 34, so there the voice is not shown to be the better sign.

**It says who clicks, not what another whale does next.** Whether two males fall silent together stays undecided: 14 of 84 pairs, against 11% expected.

## Why it matters here

A test of what a listener does next has to know who clicked. [No open collection](../experiments/caller-truth-screen.md) lets us check that for codas, and labels from one tag [behave like loudness](../theories/current/caller-audio.md).
Here two different properties of the same clicks check each other.

- **Voice.** A sperm whale's click is a row of pulses, because the sound runs back and forth in his head. The time between them grows with the head ([Growcott et al. 2011](../SOURCES.md#s-pub-published-findings)). It comes only from the sound inside the click.
- **Direction.** Seven hydrophones lay on the sea floor for a winter ([Rychen et al. 2026](../SOURCES.md#s09-whalesonic)). When a click reaches each of them tells where it came from. It uses only arrival times.

## Result

| Question | 38 test nights | Chance, or the rival | A pass needed | |
| --- | --- | --- | --- | --- |
| **1. Far ears.** The same clicks at hydrophones kilometres away: whose voice is it? | **851 of 922, 92.3%** (89.5 to 94.0), 12 nights | 50%, 97.5% of draws at most 53% | 80%, lower end above 65% and above those draws | **passes** |
| **2. Found again.** One to three minutes later a whale clicks from the direction of one of them. Whose voice is it? | **2,078 of 2,473, 84.0%** (82.2 to 84.7), 17 nights | Pace 59%, loudness 58% | 75%, lower end 60%, better than both | **passes** |
| **3. Not an echo.** The spacing at a deeper hydrophone over that at a shallow one | .999 to 1.000 for eight pairs, 84 to 93% of trains within .15 ms | An echo from the surface: 1.2 to 1.5 | .98 to 1.02, and 60% | **passes** |
| 4. The same males stay for some nights | Voices 1 to 7 nights apart agree 1.20 times as often as usual, 14 or more nights apart 1.07 times | p = .10 | p ≤ .05 | undecided |
| 5. Two males fall silent within ten minutes of each other | 14 of 84 pairs, 17% | 11%, p = .13 | p ≤ .05, also without the night that adds most | undecided |
| In order: one has been silent for ten minutes. Does the other stop in the next ten? | 8 of 70, 11% | 12%, p = .95 | as in 5 | undecided |

![Four charts. Above, two whales in one minute: their curves peak at 6.54 and 7.38 ms at the near hydrophones and at 6.54 and 7.14 ms at the far ones. Below, all cases near against far and first against later: compared with the whale it came from the voice lies along the diagonal, compared with the other whale it is scattered.](../experiments/who-clicks/voices.png)

*Above: the minute with the clearest voices. A curve shows how strongly one whale's clicks repeat themselves after a given time. Below: every case, close voices included. If the voice carried nothing, the blue points would look like the grey ones.*

[Output](../experiments/who-clicks/result.txt) · [the same scores by a second program](../experiments/who-clicks/recount.txt) · [plan, with every change before the score](../experiments/who-clicks/plan.md) · [tables and replay](../experiments/who-clicks/README.md)

## How we tried to break it

| Is it really... | Question 1 | Question 2 |
| --- | --- | --- |
| the ground near a hydrophone? | Deep hydrophone 454 of 490, the other group 397 of 432 | |
| loudness or pace? Males equally loud (3 dB) and equally fast (10%) | 88 of 96 | 168 of 205 |
| one whale and his own echo? Trains of which 30% follow another's at one fixed delay were left out, 795 of 14,632. With 15% as the limit | 714 of 776 | 1,588 of 1,902 |
| one night? Without 6 December | 380 of 417 | 887 of 1,063 |
| three nights? Without 25 November, 6 and 8 December | 41 of 43 | 233 of 280 |
| one group of hydrophones? Group A, group B | 434 of 469, 417 of 453 | 1,142 of 1,346, 936 of 1,127 |
| the hydrophone of group B that a net had moved? Before its place was measured again, after | 408 of 443, 9 of 10 | 921 of 1,111, 15 of 16 |
| only for two whales? Four or more at once | 409 of 442 | 1,170 of 1,411 |
| a few males? Each pair of males counted once | 90% of 154 pairs | 81% of 229 pairs |
| a direction that only seems the same? Arrival times of the later clicks within 15 ms of the right whale's, and farther off | | 2,050 of 2,425, 28 of 48 |
| our way to read the spacing? Read [another way](../experiments/who-clicks/result-other-spacing.txt) | 1,091 of 1,144 | 2,821 of 3,334 |
| the reading at all? [Whole curves compared](../experiments/who-clicks/curves.txt) | 860 of 922 | |
| the rule we changed before the score? [With the first one](../experiments/who-clicks/result-4ms.txt) | 812 of 882 | 1,916 of 2,288 |
| a chance above half? | 50%, both with voices of other nights and of the same night | 50% and 51%, counted after the score |

- **Second programs.** One for the scores, written by another agent from the words of the plan, gives the same counts. Another one for trains and voices found 14,630 of the 14,632 trains, voices within .02 ms. It is not in the repository.
- **A count from the words alone.** Before we asked for a review, one more agent counted everything again from the plan and the tables. It got every count and every verdict. By raw arrival times, with no direction worked out, the later clicks are nearer to the right whale's in 2,463 of 2,473 cases.
- **How long.** Right in 89% after one minute, 83% after two and 74% after three. Along one direction, in minutes in which nobody else is heard, the voice stays within .12 ms in 83% of 369 after one to three minutes and in 83% of 100 after 7 to 15. Any two minutes of a night: 28%.
  So whales that cross in front of each other may cause part of the loss, but this was not tested.

**Where the words of the plan leave a choice.** That agent also found places that can be read in two ways. The other way changes no verdict ([output](../experiments/who-clicks/readings.txt)).

| Rule | We did | The other way |
| --- | --- | --- |
| 17. A case fits several pairs of males | It joins the first: 90.2% and 80.6% | The nearest: 89.9% and 80.1% |
| 17. Pairs of males in a part of the cases | Those of the whole question: 64, 132, 115 and 198 | Formed anew: 56, 126, 114 and 196, shares within .3 points |
| 15. "A random clear train" | Clear at the far place: by chance 49.9%, 97.5% of draws at most 52.8% | Clear at its own group too: 50.3%, at most 53.0% |
| 16. Equally near to both whales | Wrong | 2 cases for the voice, 5 for the pace |
| 18. "All trains" | Of both groups: .999 to 1.000 | Of the hydrophones' own group: .999 to 1.000 |
| Equally fast, within 10% | Of the smaller pace: 88 of 96, 168 of 205 | Of the other whale's: 91 of 100, 179 of 216 |

## A first look in another ocean

[T-1857](../experiments/adeon-spacing/README.md) had measured the spacing for click trains from the sea floor off the south-eastern United States: other whales, living in groups, another recorder, other programs. We asked question 2 there too. The [rule](../experiments/who-clicks/plan.md#a-look-in-another-ocean-written-after-the-score-of-the-38-nights) was public before any spacing was compared.

| Two whales at once, one of them is heard again after 12 to 205 seconds | Right | |
| --- | --- | --- |
| **Voice** | **40 of 48, 83%** (74 to 96) | more right than wrong in all 8 encounters, p = .004 |
| Pace | 34 of 48, 71% | |
| Loudness | 22 of 48, 46% | |
| Voice, whales closer than .1 ms | 16 of 24, 67% | |

That meets what the rule asked for "the same there". **But the rule asked for less than question 2 does. It did not ask that the voice beats the pace, and that is not shown:** 40 against 34, the difference is 0 to 35 points. If the whale has to come back within 3° in place of 5°, his pace does as well, 27 against 26 of 32.
It is small too. 24 of the 48 cases are from one encounter. In 20 the whale was silent for 15 seconds or less, and all 20 are right. The program there ends a train after 12 seconds of silence, so these may be one train cut in two. After longer silences it is 20 of 28 (71%). No far hydrophone checks the way of the sound there.
It will also help less often. Of two whales heard at once there, [about half](../theories/failed/id-angularcollision.md) lie within .15 ms of each other. When whole trains were matched between two recorders by spacing alone, [19 of 37](../theories/current/id-echoretrieve.md) were right.

## One click is not enough

[T-2110](../theories/current/s09-wideband-hear.md) took single clicks from drifting buoys of the same expedition. After 20 to 60 seconds they hardly named the male, and the spacing of the pulses did no better than the other signs. In the Atlantic single clicks fade as fast ([T-1435](../theories/current/adeon-click-attribution.md), [T-1858](../theories/current/adeon-timescale-decay.md), also checked by direction).
We see that too. Read from one click of the later whale, the voice is right in 62%. From five 74%, from ten 78%, from twenty 82% ([output](../experiments/who-clicks/fewer.txt)). The sign was there. It takes about ten clicks to read it.

## Does the other male stop too? Not decided

- **The count.** 14 of 84 pairs, 11% expected. Without 7 December, where 4 of 5 did, 13% and p = .64.
- **The same question elsewhere.** [T-2599](../theories/current/joint-silence.md), merged while we wrote this page, asked it in the Gulf of Mexico: 87 of 254 pairs within five minutes, 66.7 by chance, undecided too. Both lean the same way, and neither settles it.
- **A lead, not a result.** The two other ways to measure give 16 of 77 (p = .005, but .28 without 8 December) and 21 of 81 (p = .012, and .049 without 7 December). The last would have passed, but the verdict was tied to the first way.
- **Nothing in order.** 8 of 70, and 6 of 61 and 4 of 60 the other ways, each below what is usual. If there is something, they stop at one moment. Food that moves away would do that too. Noise rose by .8 dB in the middle when they stopped together and by .2 dB when not ([checks](../experiments/who-clicks/checks.txt)).
- **The planned side counts** show nothing either. A cause that sweeps the whole fjord would show 4 km apart too, and it does not. Both begin within ten minutes of each other: 16 of 128, 10% expected. Males heard at the two groups, 4 km apart, end together in 3 of 72 (12% expected, p = .07) and begin together in 8 of 119 (10% expected).
- **Little reach.** We had 84 pairs, not the 135 we planned with. In [made-up seasons of this size](../experiments/who-clicks/power-season.txt) a habit of 10% passes in 45 of 200, one of 25% in 134. So this does not say that they do not react.
- **Whether the same males stay for some nights** is open too: p = .10, and .04 when the spacing is read the other way. The difference stays between .11 and .16 if voices count as one at up to .04, .05 or .06 ms.
- **Looked for before the score,** on the nights that chose the rules: whether a neighbour's pace, arrival or silence changes the other's pace, course or clicking. [Nothing stood out](../experiments/who-clicks/plan.md#already-seen).

## What this does not show

- **No names.** Males closer than .1 ms cannot be told apart: 159 of 261 and 440 of 706. From .1 to .2 ms it is 71% and 75%, above that 92% or more and 83% or more. A like voice on another night may be another male of his size.
- **Not codas.** They have few clicks. Our voices rest on 29 clicks in the middle.
- **Not everybody.** In 28% of the pairs heard together both can be read, and a fifth of these are too close.
- **No whale was seen.** Direction and voice come from the same clicks, one from when they arrive, the other from how they sound.
- **One place, one winter, males only,** apart from the small look in the Atlantic. The same males may click on many nights.
- **The progress bar stays.** For hunting clicks of males, loudness, pace, echo and the ground near a hydrophone are ruled out as the reason. Stage 1 asks who made each call, and we have not tried calls.

## What it is good for

- **A yardstick.** [One table](../experiments/who-clicks/README.md#the-table-one-row-for-each-whale-in-each-minute) has direction, voice, pace and loudness of 14,632 trains. Any rule that names callers by sound can be checked against the directions, without the 582 GB of recordings.
- **Tests of listeners.** With ten clicks or more and voices .2 ms apart one can say which of two males clicks in a given minute. Where that fails, leave the minute out.

## Next

1. **Calls.** [T-1539](../experiments/hawaii-codas-card.md) lists codas off Hawaii with the direction they came from. Does the spacing of their pulses tell the callers apart there? That is what stage 1 asks.
2. **Another array, same rules.** Two groups of hydrophones kilometres apart and two whales at once. ETH's [second winter](http://hdl.handle.net/20.500.11850/795682), 2025/26, has the same recorders, but its description names killer, humpback and fin whales and no sperm whales.
3. **Falling silent together,** once, by the same rule, on the hours of the same winter that we did not open: 04:00 to 20:00 UTC, 4,992 files. With ends in rising noise left out beforehand, as T-2599 advises, and with near and far pairs apart.
