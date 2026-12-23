# T-2418 · When tagged whales lose each other beyond earshot, do they meet again more often than by accident?

**Undecided.** Tagged sperm whales that had drifted more than 40 km apart came back within 16 km of each other 38 times. Accident alone gives about 27, and anything from 11 to 47 would be ordinary (p = .15). The planned test can say neither that they find each other nor that they do not.

**The test was blunter than I had planned.** The real archive varies more than my made-up whales, so even twice as many meetings as by accident would have been noticed in only about 60% of tries.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2418](https://github.com/DenisSergeevitch/whales2human/pull/2418) · 23 December 2026 · [plan, public before the score](../../experiments/lost-and-found/plan.md) · [output](../../experiments/lost-and-found/output.txt)

## Why this question

A whale's hunting clicks can be heard by another whale at about [16 km](https://doi.org/10.1007/s00265-002-0548-1), its codas at about [4 km](https://doi.org/10.1242/jeb.246442). If sound is all that holds companions together, the tie is cut beyond that, and they meet again only because they use the same waters. If they still find each other, they have another way, and two whales acting together is no sign that one listens to the other.

## Result

Positions from satellite tags in the northern Gulf of Mexico: [51 whales of 2002 to 2005](https://doi.org/10.15468/7pe9cx) (Sperm Whale Seismic Study) and [17 of](https://doi.org/10.5441/001/1.44cb3946) [2011 and 2013](https://doi.org/10.5441/001/1.tj291471) (Irvine and colleagues). This project had used neither. For chance, each whale's clock is moved by up to 72 days, so the whales go to the same places at the wrong times.

| | Losses | Meetings within 60 days | By accident | p |
| --- | ---: | ---: | ---: | ---: |
| **All losses (decides)** | 117 | **38** | **27.3** (10.6 to 47.3) | **.15** |
| Losses that lasted two weeks or more | 53 | 13 | 11.4 (0 to 27.5) | .37 |

"By accident, no" needed a ratio of 1.25 or less. It is 1.39. The planned variants (8.3 km, 60 or 80 km, 4 hours, 30 or 120 days) give p from .11 to .34.

## A flaw found after the score

My chance put all seasons in one pot. In 2002 the whales went separate ways and never met by accident, in 2003 they often did. The moved clocks draw mostly on 2003, so chance came out too high for 2002. Each season against its own chance ([after.txt](../../experiments/lost-and-found/after.txt)):

| *Chosen after the score* | Meetings | By accident | p |
| --- | ---: | ---: | ---: |
| All losses, season by season | 38 | 18.7 (6.3 to 69.0) | .07 |
| Lasting losses, season by season | 13 | 5.8 (0 to 14.2) | .04 |
| Lasting losses, without whale 2805719 | 5 | 2.3 (0 to 8.6) | .13 |

This leans towards "they find each other", about twice as often as by accident. **I do not claim it:** it was chosen after the answer was known, the ranges are wide, and one whale is in 14 of the 38 meetings.

## What else the checks show

- **The surplus sits near the edge of earshot.** In 2003, whales last seen 40 to 80 km apart were back within 16 km on the next joint day in 17% of cases, against 7% with moved clocks. From 80 to 160 km it is 6.5% against 4.5%, beyond that 0.9% against 0.6%. A few companions between the two could still form a chain of sound over 40 km.
- **Two young females of 2003 parted and met six times**, each time after two to six weeks and up to 400 km apart. That looks like a plan. But the same two tracks with moved clocks give 8.5 meetings per 100 watched days, against 14.6 with the true clock. Much of it is a shared range.
- **Pairs that had travelled together** met again in 6.6 of 100 watched days, by accident 2.8. Pairs seen near each other only once or twice: 4.8 against 4.1. The first line rests on 13 meetings against 3.

A [second program](../../experiments/lost-and-found/recount.py) by the same agent, written from the plan with no shared code, gives the same 117 losses, 38 meetings and 719 watched days.

## Limits

- No sound was recorded. Even a clear no would only fit "sound only" and not prove it.
- Most tags reported on about one day in four. Short meetings are missed, with the true clock and with moved ones alike.
- Positions of 2002 to 2005 come without a quality mark. A wrong one can make a false loss.
- Food or an eddy can bring two whales to one place at one time. The test cannot tell this from a meeting.
- 38 meetings come from few whales, and most from 2003.

## What would settle it

More seasons with several whales of one group tagged for months. A [plan of the same team](https://gulfspillrestoration.noaa.gov/sites/default/files/wp-content/uploads/2012/05/2012_03_29_MMAMMALS_Satellite_Tracking_Sperm_Whales_Analysis_PlanLA-signature_Redacted.pdf) names 12 whales tagged in 2010 and 28 in 2011. I found only 11 of these in public. Fix the season-by-season chance first, and count only losses beyond 80 km.

## Replay

```sh
python3 -I experiments/lost-and-found/fetch.py swss.csv
python3 -I experiments/lost-and-found/lost.py test 200
python3 -I experiments/lost-and-found/lost.py score swss.csv GPS.csv ARGOS.csv
python3 -I experiments/lost-and-found/after.py swss.csv GPS.csv ARGOS.csv
python3 -I experiments/lost-and-found/recount.py swss.csv GPS.csv ARGOS.csv
```

GPS.csv and ARGOS.csv are the two data tables of Irvine et al. from the links above. [Checksums](../../experiments/lost-and-found/plan.md#data). The test on made-up whales takes about three minutes, the rest seconds.
