# [NEW] · When one whale falls silent, does the other stop hunting sooner?

**Perhaps by about a minute, and we do not count it as shown.** Two sperm whales hunt at depth
and one stops clicking. On seven dates the other then ended its own clicking 1.3 minutes sooner
than it did with the companion's clock moved. That passed the rule we had written down (p = .038).

The strictest comparison came afterwards, and it does not confirm this. Set against **other dives of the
same whale at the same minute**, the listener ended 0.7 to 1.0 minutes sooner, which could be chance (p = .23 and .12).
What is left sits in dives the two whales began within 15 minutes of each other. In the other dives there is nothing.
A shared dive would do that without anyone listening.

@gulldan with Claude · [plan and definitions](../../experiments/companion-stop/plan.md)
· [first commit, before any score](https://github.com/gulldan/whales2human/commit/501328b834e310cae4205494d6cbaaa953444ef5)
· [full output](../../experiments/companion-stop/output.txt).
Exploratory. Every date had been used in this repository before.

## The bet

A hunting whale clicks about twice a second, and a whale in range can hear those clicks end.
[#180](../failed/gulf-click-clock.md) had looked at three such moments. Check D3 of
[#429](https://github.com/DenisSergeevitch/whales2human/pull/429) looked at the next two minutes only
and had 19 cases where it needed 20. We asked about the whole rest of the hunt.

A stop is the last click of a companion's hunting dive, at 100 m or deeper, followed by eight silent minutes.
The listener is the other tagged whale, at least five minutes into its own hunting dive, deep and not climbing.
We forecast how long its dive will last from its earlier dives and one average dive of 44 whales tagged alone.
Then we ask if the real end comes sooner.

## What happened

Minutes from the forecast end of the dive to the real one. Negative means sooner.

| Date | Cases | True clock | Moved clocks | Difference | p |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2002-09-11 Gulf of Mexico | 8 | −0.8 | +3.5 | −4.3 | .056 |
| 2014-04-29 Dominica | 6 | +0.7 | +1.5 | −0.8 | .37 |
| 2015-03-02 Dominica | 3 | −3.2 | −0.9 | −2.3 | .055 |
| 2015-03-19 Dominica | 10 | +0.2 | −0.2 | +0.5 | .64 |
| 2015-04-01 Dominica | 5 | +0.2 | −0.5 | +0.7 | .75 |
| 2018-05-20 Dominica | 5 | −2.4 | +0.6 | −2.9 | .023 |
| 2021-08-03 Azores | 6 | −2.1 | −2.4 | +0.2 | .56 |
| **Mean of these seven, which decide** | **43** | **−1.0** | **+0.2** | **−1.3** | **.038** |
| 2010-08-10 Azores, clock known to a minute | 5 | +0.3 | −0.9 | +1.2 | .73 |
| 2010-08-16 Azores, clock known to a minute | 7 | −1.5 | −1.5 | 0.0 | .49 |

| Step of the [frozen rule](../../experiments/companion-stop/plan.md#decision) | Result | |
| --- | --- | --- |
| Sooner on measured clocks, p ≤ .05 | −1.3 min, p = .038 | passed |
| The three dates D3 did not score lean the same way | −1.0 min, p = .17 | passed |
| Dives begun three minutes apart, p ≤ .10 | −1.6 min, p = .025 | passed |
| Sooner without any one date | −0.8 to −1.6 min | passed |

By the plan this reads "supported on reused recordings". We hold it lower than that, for the reasons below.
**The second step was weaker than it looks.** 2002-09-11 sits in both sets, and it carries that step alone.
The two dates that only that step adds show nothing.

## Trying to break the answer

Everything here was [chosen after the score](../../experiments/companion-stop/checks.py).

- **Same whale, same minute.** No moved clocks here. We take all dives of the listener that were still going at the minute
  the companion stopped, and ask if the one with the stop ended sooner than the others. It did, by 0.7 minutes with each dive set against
  its own forecast (p = .23, 37 cases) and by 1.0 minute in plain length (p = .12). With the two nominal clocks added, 0.5 and 0.8
  (p = .29 and .14). The first version finds a planted reaction in 37% of trials if one listener in ten follows, 75% for two in ten and 91% for three.
  **So a strong habit of following is unlikely, a weak one stays possible.**
- **Dives out of step.** Same comparison. Where the two dives began at least 15 minutes apart, the listener ended 0.2 to 0.3 minutes *later*
  (p = .54 and .58, 15 cases). Closer than that it ended about two minutes sooner (p = .05 and .10, 22 cases).
- **Listeners already in their longest dive.** Five of the 43 had no other dive that lasted to that minute. Their own past says the end is near,
  and our forecast ignores that. Without them the frozen test itself gives 1.0 minute and p = .070.
- **No rush to stop.** Three of 36 listeners ended within about two minutes of the companion. Their other dives predict 4.6.
- **Another moment gives as much.** When the companion *begins* a dive, the listener goes on 1.5 minutes longer than with moved clocks.
  Dives that overlap may simply tend to end together.
- **A few dives carry it.** 23 of 43 listeners ended sooner than forecast, no more than with moved clocks.
  With each case capped at five minutes p is .059. Without 2002-09-11 it is .14.
- **How we count.** Other weights, a silence of 5 or 12 minutes, starting ten minutes into the dive or a minute of error in the 2002 clocks
  give p from .022 to .048.
  Letting moved clocks with one or two cases in gives .090. Keeping only those with nearly the true number of cases gives .003.
  All nine dates together give .072.
- **Recount.** A second agent wrote its own [program](../../experiments/companion-stop/recount.py) from the plan, without seeing our code or numbers. It finds
  the same 43 cases, the same score on every date and p = .040.
- **One whale on both lists.** A companion's list could hold the listener's own clicks. On the dates without shared-click clocks we find at most
  12 matching runs at one offset, against 491 where it does happen. Where it happens, we left out a minute on either side.

## What this does not say

- Nothing about shared prey. Both whales may leave a patch when it is spent.
- Nothing about Norway. On the 2019 pairs whales click almost up to the surface, so there was no silence at depth to test.
- Nothing about whether the listener heard the stop. We know sound passed between the whales on each of the seven deciding dates, not at that moment.
- The 2002 clocks are a [fit made after its own accuracy test had failed](../failed/gulf-tag-depth-clock.md). It still puts each tag's depth within
  2–4 m on the half of the day it was not fitted to.
- A stop is known only after eight minutes of silence. This is a link, not a live forecast.

## What would settle it

New paired tags on one measured clock. Score each listener against its own other dives at the same minute, and decide on dives
begun at least 15 minutes apart. Our seven dates gave 15 such cases. At that yield it takes roughly 20 paired dates to see two followers in ten
four times out of five, and about 60 to see one in ten. More tests on these ten dates will not help.

Data: [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), Marques and colleagues, no licence stated, read for local
analysis, no rows included. The clocks come from @lazarevtill's [#429](https://github.com/DenisSergeevitch/whales2human/pull/429),
[#996](../failed/gulf-tag-depth-clock.md) and [S300Z](../../SOURCES.md#s300z-azores-overlap-and-short-depth-bins).
