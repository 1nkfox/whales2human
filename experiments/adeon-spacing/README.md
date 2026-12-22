# Pulse spacing of sperm whale clicks, for the ADEON click trains

@yesetsissenov with Claude Code (Opus 5.6) · [#NEWPR](https://github.com/DenisSergeevitch/whales2human/pull/NEWPR) · 22 December 2026 · adds one measure to [the click trains](../adeon-trains/README.md), a by-product of [#1545](https://github.com/DenisSergeevitch/whales2human/pull/1545)

**942 click trains now have a pulse spacing in milliseconds, on which two programs agree.** A sperm whale click is a row of pulses, and the gap between them grows with the whale's head. So the spacing sorts whales by size. **It is given in ms, not in metres:** we found no stated prediction error for any equation that turns it into a length.

- [spacing.csv](spacing.csv): one row for each of the 3,640 trains tried, 942 with a value.
- [pairs.csv](pairs.csv), [planted.csv](planted.csv): the checks. [minutes.csv](minutes.csv): pace per train and minute.
- [adeon_spacing.py](../adeon_spacing.py) prints every number below and measures trains again from the public sound.

## How to join it

`file` and `train` are the same as in [adeon-trains/trains.csv](../adeon-trains/trains.csv). 692 values belong to rows with `echo = no` there. The other 250 are from the second Blake Escarpment recorder, which that table leaves out. They repeat the same encounter, so their `train` is empty. **Leave them out when you count.**

| Column | Meaning |
| --- | --- |
| `spacing_ms` | Mean of the two programs. Empty unless both accept and differ by at most 0.3 ms. **Use this one** |
| `first_ms`, `second_ms` | Each program's own value, empty if it did not accept the train |
| `first_grade`, `second_grade` | A: both halves of the train agree within 0.15 ms. B: they do not. none: not accepted |
| `unclipped_ms` | The same mean without the limit that both programs put on single peaks. See the known flaw |
| `row`, `recorder`, `start_s`, `end_s`, `clicks_used` | Row number used by pairs.csv, recorder, first and last click used, clicks without another within 18 ms |

## How it is measured

Twelve clicks in a row give one curve (a cepstrum), and the curves of a train are added. A spacing that belongs to the whale stays at one lag. A moving echo does not. A value counts if its peak beats 400 sets of randomly shifted curves and the autocorrelation shows the same lag within 0.15 ms. The search runs from 1.9 to 9 ms. The second program was written from a description, before its author read the first one's code. Both use the same click trains.

## How good is it?

| Check | Trains or pairs | Within 0.15 ms | Within 0.3 ms |
| --- | ---: | ---: | ---: |
| Same train, two programs, both accept | 964 | **96%** | 98% |
| Same whale at two recorders, first program | 106 | 76% | 89% |
| Same, second program | 112 | 80% | 93% |
| Same, second program, both graded A | 64 | 95% | 98% |
| Other whales of that day, for comparison | 976 | 38% | 70% |
| Planted whales, where both programs agree | 124 | **89%** | **93%** |
| of these, pulses leave the head near its axis | 95 | 100% | 100% |
| of these, pulses leave far from the axis | 29 | 52% | **69%** |

- **Expect about 7% of the values to be wrong by more than 0.3 ms.** Of 90 planted trains with one pulse and echoes, one got a value on which both agree.
- **Whales heard far off their axis are the weak point,** and agreement of two programs does not cure it. Such values also lean low, by about 0.11 ms. We do not know how many real whales are like this.
- **The two recorders stand 89 m apart,** so they hear a whale from nearly the same side. Their agreement tests noise, not angle. All 448 pairs are from one encounter (28 October to 4 November 2019), and none of the 64 best pairs is over 3.5 ms. **It is a check of small whales in one encounter.**
- **22 trains got two values more than 0.3 ms apart** although both programs accepted them. They have no `spacing_ms`. The way of averaging and the start of the time window account for 12 of them. Six stayed with the second program, and four are not explained.
- **Large values are few:** 39 over 5.5 ms, of which 17 are from 6 and 7 June 2020. Twelve are from the encounter of October 2019, where they are 1 in 40 and stay doubtful.
- **Echo from the bottom and ringing of the instrument** were checked and not found. A bottom echo would change with the whale's height. In all 12 groups of 12 or more trains one fixed spacing fits better.
- **Known flaw:** both programs limit single peaks, which can flatten the top of a very clear train and make the value too low (up to 0.2 ms in made-up trains). In the real trains it moves 5 of 942 values by more than 0.1 ms. `unclipped_ms` shows it.

## Not good for

- **Length in metres.** The equations rest on 11 to 33 whales each. Two theses say that theirs may not suit [small whales](https://hdl.handle.net/10523/9551) or [females and calves](https://ourarchive.otago.ac.nz/handle/10523/10260). At 6.5 ms the equations we compared give 13.3 to 14.3 m.
- **Counting whales.** One whale leaves several trains.
- **How common each size is.** 74% of the trains tried have no value, and loud, near whales get one more often. No value does not mean a small whale. Calves under 1.9 ms were not searched.
- **Sex or age.**

## Do whales click faster in company?

**Not shown.** In encounters where fewer whales are heard at once, they click more slowly. That could be an effect of company, or of which whales travel alone.

- **Inside encounters** whales of one size class (under 3.5, 3.5 to 5.5, over 5.5 ms) were 1.5% slower in minutes when they were heard alone (95% range -3.1 to +6.2%, 15 encounters, p = .49). The gap between encounters is about 25%.
- **Between 23 encounters** pace and the number of whales heard go together (r = -0.89), and with spacing held fixed too (r = -0.72). So spacing, as measured here, does not explain the link. We do not know what does.
- This is exploratory, on dates looked at many times. "Alone" means that no other whale was heard. When we added sound of one group to another, 43% of whale-minutes were lost, more beside slow whales, and that pushes the link the same way.
- **Controls were simpler than planned.** Company taken from other encounters used the 25 possible shifts, not 200 (range -4.9 to +4.8%, the real value inside). Error in the size was handled by a formula, not by simulation. Moving company by whole recordings was not run. These three are not in the program.

## Is anything of a future test in here?

No. All recordings are development files of #1545. None that it holds out or has set aside was opened. No single click times are included, and no click of one whale was timed against another's. Our register of used dates, asked for each site, says:

> RESULT: clear by the register; lists it does not hold are named in report.md

## Rebuild and compare

Set up the environment of the [click trains](../adeon-trains/README.md#rebuild-and-compare), then from the root of a clone:

```sh
"$D/env/bin/python" -s -E experiments/adeon_spacing.py                          # all numbers in the tables, 3 random recordings from sound
"$D/env/bin/python" -s -E experiments/adeon_spacing.py --check all --procs 4    # all 593 recordings
```

Expect `3 recordings give the same two values and grades`. We ran the full check: 3,640 of 3,640 trains in all 593 recordings give the same two values and grades. The tests for bottom echo, ringing and the causes of the 22 differences are not in the program. The planted whales are given as results, not as sound.

## Source, terms and credit

Sound: University of New Hampshire and JASCO Applied Sciences. 2020. ADEON Raw Passive Acoustic Data. NOAA National Centers for Environmental Information. https://doi.org/10.25921/0ysj-0c90, accessed 22 December 2026. **Please cite ADEON.** The archive names no licence. No sound is included. [Terms](../adeon-trains/README.md#source-terms-and-credit).

The planted pulses follow [Zimmer et al. 2005](https://doi.org/10.1121/1.2082707). Equations: [Gordon 1991](https://doi.org/10.1111/j.1469-7998.1991.tb04807.x) and Rhinelander and Dawson 2004, both only as quoted in the [thesis of Growcott](https://hdl.handle.net/10523/9551), [Growcott et al. 2011](https://doi.org/10.1121/1.3578455) (abstract only), and the [thesis of Dickson](https://ourarchive.otago.ac.nz/handle/10523/10260). A helper agent read these. No person has checked this table.
