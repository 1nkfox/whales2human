# Amendment 1, 24 December 2026: planted effects and the forecast check

Post hoc. Written after the score was known and after the [review of #2528](https://github.com/DenisSergeevitch/whales2human/pull/2528#pullrequestreview-6490102349) found three faults.
The rules below were committed before any corrected number was computed. [plan.md](plan.md) is left as it was frozen. All earlier outputs stay in [results](results/).

## The three faults, checked on the reviewed code

| Fault | What we found when we checked | Verdict |
| --- | --- | --- |
| **1.** Planted listeners stop after the companion's *real* end, not its end in the made-up world | With every listener planted, only 51% end within five minutes after the companion's made-up end. In 10% that companion was already silent when the listener began. 48 companions are listeners themselves and could be planted too. The listener never saw that, and in 24 cases came before its companion in the old order | Valid |
| **2.** The forecast compares a hunt with the mean of the whale's *other* hunts, later ones included | 64 of 89 forecasts used a later hunt, 25 of them nothing else. The [plan](plan.md#checks-reported-whatever-they-show) itself asked for this, so the fault is in the plan and not only in the code | Valid |
| **3.** Weights in the fit on the other dates use the spread of hunts on the left-out date | Making only the left-out hunts more uneven moves that fit, for example from +0.019 to +0.027 without 2010-08-16 | Valid |

## What does not change

The slope, both p, the 95% range and the planned checks other than the forecast. None of them uses planted effects or the forecast.
Their weights come from all dates, as the plan says. That is right for describing these dates, and every dealt or moved draw keeps each whale's set of hunt lengths and so its weight.

Two numbers in the frozen rule were *chosen* with the faulty planted effects: p ≤ .10 for moved clocks and the line at −0.08. Both stay as frozen. Their stated meaning is checked again below.

## Corrected rules

**1. Made-up worlds.** Each world is built whole and then scored as if it were the real one.

- Starts stay. Each whale's hunts are dealt as in the plan, and a hunt takes its own clicks along to its new start.
- On each date hunts are then taken in the order they begin. The companion is found by the plan's row rule *in the made-up world*: its latest run, with a click in the last 60 s. A companion begins earlier, so its end is already settled, planted or not.
- With the given chance the listener ends 0 to 300 s (uniform) after that made-up end. As before the hunt must last 600 s and fit before the listener's next run, and in one version it may only get shorter. Where a hunt is lengthened the whale is taken to click throughout.
- Rows, head starts, weights and the slope are then worked out from the made-up world alone.

2,000 worlds a line. For the first 400 the whole frozen rule is applied, with 199 dealt and 99 moved draws and 999 draws of dates.
To show what the end point alone does, we also give the slope with the old rows and weights and only the end corrected.

**2. Forecast.** At a listener's first click only its *earlier* rows of that day may be used. They are over by then.

- *Main version.* Predicted hunt = mean of the earlier rows' hunts, plus slope × (head start − mean of the earlier rows' head starts). No earlier row, no forecast.
- *Second version.* The same, but a first row uses the plain means of hunts and head starts over all rows of the other dates. Every row gets a forecast.

Whether a hunt qualifies at all is known only when it is over. So this is a forecast of the length of hunts that turn out to qualify.

**3. Weights.** For each left-out date the spread and the weights are worked out from the other dates only. This holds for the forecast and for the slope without each date.

## What may be claimed, fixed now

- The verdict of the frozen rule is stated as before, together with what −0.08 stands for in the corrected worlds.
- A share of listeners is called *unlikely* only if a slope as high as the one seen, or higher, comes up in **under 5%** of its corrected worlds, both when hunts only get shorter and when they may also get longer.
- If no share passes, the page says that the test cannot exclude the habit at all.

## Commands

```sh
"${P[@]}" experiments/head-start/amended.py "$D/S429C/clall.txt" --test        # the three faults are gone, no results
"${P[@]}" experiments/head-start/amended.py "$D/S429C/clall.txt"               # corrected planted effects and forecast
"${P[@]}" experiments/head-start/recount_amended.py "$D/S429C/clall.txt"       # second program
```

The [second program](recount_amended.py) builds on [recount.py](recount.py) and shares no code with the first. It lays the clicks of each made-up world out one by one and reads them again. It repeats the forecast, the slope without each date and, with 500 worlds a line, the planted slopes.
The same agent wrote both.
