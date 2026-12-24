# T-2732 · Weekends, magnetic storms and thunder over the sperm whales of the Gulf

**None of the three shows.** Seven years of clicks at three recorders in the Gulf of Mexico let us ask questions that a tag of one day cannot. At weekends sperm whales are heard as often as on working days: +1.0% (error 2.8%), and +0.7% (error 1.2%) at 16 other recorders. In the first days of a magnetic storm nothing certain happens, and a lead from a second count was gone at the 16 recorders. On days with lightning over the recorder the whales click as usual: -0.4% (error 7.5%).

2026-12-24 · four planned votes, none passed · @boris-timofeenko · [#2732](https://github.com/DenisSergeevitch/whales2human/pull/2732) · [Plan for the week and the storms](../../experiments/gulf-calendar/plan.md) in [4da2ea9](https://github.com/boris-timofeenko/whales2human/commit/4da2ea9300548f18f12e92649e4c63199d1e914a), [for thunder](../../experiments/thunder/plan.md) in [f413d34](https://github.com/boris-timofeenko/whales2human/commit/f413d34c806276b7da6349df6ab5935bfa748aef), [for storms at 16 recorders](../../experiments/gulf-calendar/plan-storms.md) in [d525ec5](https://github.com/boris-timofeenko/whales2human/commit/d525ec5451dc0b6f13f2a4f5f1a466a23a91d1d7), each before its score · [Outputs](../../experiments/gulf-calendar/results/), [thunder](../../experiments/thunder/results/score.txt)

## Why these three

Each has a cause that whales cannot share with the season or the food.

- **The week.** Only people have one. [T-1409](weekend.md) looked for it in calls, could not tell, and asked for a recorder that runs for months.
- **Magnetic storms.** [Vanselow and others (2018)](https://doi.org/10.1017/S147355041700026X) suggest that they lead sperm whales astray before mass strandings. Whales that lose their way should be heard more or less often at a fixed place.
- **Lightning.** A stroke into the sea is among the loudest natural sounds under water, and nature chooses the time. We found no study of whales or dolphins under lightning (one search on 24 December 2026).

## What came out

The outcome is the share of five-minute bins with sperm whale clicks, or of hours at the 16 recorders. Changes are in percent of the mean share.

| Question | Change | Error | p | Compared with |
| --- | ---: | ---: | ---: | --- |
| **Saturday and Sunday, 3 recorders, 790 site-weekends** | **+1.0%** | 2.8% | .73 | 2.5 days before and after |
| by day, 06 to 18 local | +2.3% | 3.5% | .51 | the same |
| by night | +0.4% | 2.9% | .90 | the same |
| 16 other recorders, 986 site-weekends, not planned | +0.7% | 1.2% | .59 | two days before and after |
| **First three days of a storm, 37 storms** | **-9.7%** | 11.3% | .36 | the three days before |
| **Storm days and the two after, 16 other recorders** | **+3.4%** | 4.1% | .81, one-sided for fewer | all other days |
| **Lightning, 30 strikes or more within 15 km, 252 days** | **-0.4%** | 7.5% | .96 | days without any within a week |
| 100 strikes or more, 82 days | -15.5% | 13.0% | .24 | the same |

**A lead that did not hold.** The [second program](../../experiments/gulf-calendar/check.py) counts all storm days and not only the first ones. It gave -10.9% (-22.4 to -0.5) on the three recorders. We froze that reading and took it to the 16 others, where it is +3.4%. The lead is dropped. For the week (+1.2%, -3.5 to +6.3) and for lightning (+4.8%, -6.8 to +16.0) the second program agrees with the first.

## What this excludes and what not

- **The week.** With both sets a weekend change of 4% would be seen. The recorders lie on the open slope. Boats close to a coast are another matter.
- **Magnetic storms.** A change of a third in the first three days is excluded at the three recorders, one of a tenth over the storm days at the 16. Storms in the Gulf shift the field less than in the North Sea, where the strandings were. The whales of the Gulf live there all year, and those that stranded were on the way.
- **Lightning.** A storm lasts an hour or two and the strikes are counted by the day. A silence of minutes would be lost in this count.
- Presence is not behavior. A whale that turns round and stays in range changes nothing here.
- The two sets overlap in time (2010 to 2012), so they share some storms and weekends. They do not share places.

## What to preserve

- **False calendars.** A week of 6 or 8 days gives the error of a weekend score without looking at the real one.
- A lead from a second program is worth an independent place, and this one failed there.

**Next decisive test.** Raw sound of the Gulf is open for 2018 to 2020 ([SRHGOM](../../SOURCES.md#srhgom-gulf-rockhopper-recordings)), and a weather satellite times every flash over it. Do clicks stop in the minute after a near stroke?
