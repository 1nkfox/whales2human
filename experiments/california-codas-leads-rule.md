# Rule for the nine leads of #1507, written before any sound or picture of them was opened in this lane
22 December 2026. Known beforehand: the tables of the #1507 page (gaps, delays, silence, peak frequency) and that two readers saw clips of 2 s margins.

## Items on one shuffled sheet (numbers only)
- 9 leads.
- 18 real codas of other whales (not the wearer) from open tag sound (S07, DSWP, 2 March 2015), 4-10 clicks, unclipped. Each click is cut with its own pulses, put into a buoy recording at the level (dB over noise) and delay range of a lead, two per lead, with a common delay and, in half of them, an upside-down surface copy. Level matched to 1 dB.
- 18 rejected rows: 9 that failed only the rhythm rule of #1507, 9 "likely" ones that both readers of #1507 marked "no". Two per lead.
- 9 empty places: random marks where the finder proposed nothing.
- Controls come from files that #1507 opened, same encounter as the lead where possible. No two windows (±11 s) of the sheet overlap in time.

## Measures (same program for all items, on freshly fetched sound)
A. At least 4 clicks found again at one delay (within 0.15 ms of the row's median), SD of delays at most 0.05 ms, none missing between.
B. Apart: no click at the same delay (0.15 ms), at most 6 dB weaker than the row's median, within 2 largest gaps before or after.
C. Alike: median pairwise correlation of the row's clicks at or above the 95th percentile of random sets of as many clicks of like level (4 dB) at other delays in the same file.
D. Even: SD of levels at most 3 dB.
E. No going on: fewer than 3 gaps within 20% of the row's median gap between neighbouring clicks at this delay in the 10 s before and after.
**By measure a coda = A to E.** The measure counts only if planted real codas pass at least 3 times as often as rejected rows and at least 50% pass.

## Judges
A fresh judge sees only the sheets and a marking rule: coda, unsure, no. Counts only if at least 70% of real codas and at most 10% of rejected rows and empty places are marked coda.
I mark too, before the key is opened, but I know the leads' gaps from the page, so my marks are not blind and decide nothing.

## Verdict
- **Supported**: fresh judge says coda and the measure passes.
- **Closed as not a coda**: fresh judge says no and the measure fails.
- **Open**: anything else. "Supported" is still not proof: no person has listened.

## Voices
One row at one delay is one voice or two at the same elevation. A second voice needs at least 3 clicks alike to each other within 3 s of the lead at a delay more than 0.5 ms away, that are not copies (same gaps to 3 ms, or a constant lag to the lead's clicks).

## Reported, not used in the verdict
Surface copy (constant lag, other delay), second pulse, clicks and published detections in the minutes around (only files #1507 opened, and NOAA's list).
Tue Dec 22 06:44:04 PM UTC 2026

---

*Everything above is the rule as it was written. Added on 22 December 2026 after the [review of #1686](https://github.com/DenisSergeevitch/whales2human/pull/1686), which found that the part "Voices" had never been scored.*

## How "Voices" is counted, written before counting it
The runs the finder had listed near the nine leads were already known, so this reading is not blind. The rule leaves "alike" and the grouping open. We fill them from its own part C and from the check for surface copies already made:
- **Clicks:** all detected clicks from 3 s before the row to 3 s after it, at a delay more than 0.5 ms from the row's.
- **Rows:** the loudest click first, then all within 0.15 ms of its delay, centred once on their median. Then the loudest of what is left. A row needs 3 clicks.
- **Alike:** as in part C, the median correlation between its clicks (the 10 loudest, if more) reaches the 95th percentile of 300 random sets of as many clicks of like level (4 dB) at other delays in the file.
- **Copy:** at one constant lag, at least 3 clicks and 60% of the judged row have a click of the other row within 3 ms.
- An item **meets the voice rule** if at least one row is alike and not a copy. All 54 items are counted, because other whales click in most of these files. Only a clear excess of the leads over the 18 rejected runs and 9 empty places would say anything about the leads.
- Clip 330 is counted the same way, with its own clicks, against clip 181.
