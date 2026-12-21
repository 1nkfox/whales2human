# W02 · Five clicks and a long dive

**The first five clicks gave a useful clue to how long the caller would stay down.** That clue might be available to another whale. We have yet to show that a listener uses it.

For each of 45 excursions off Dominica, take the first eligible call assigned to the whale wearing the tag. When its fifth click arrived, the tag had to be deeper than 10 m. Start the clock there. A return means spending five continuous seconds at 10 m or shallower.

| First to fifth click | Away at least 20 min | Back sooner | Median time to return |
| --- | ---: | ---: | ---: |
| Under 0.5 s | **19** | 1 | 46.1 min |
| At least 0.5 s | **2** | 23 | 2.3 min |

## The five trips that matter most

A simple forecast gets **42 of 45** right. Exchanging fast and slow labels among excursions recorded by the same instrument gives **26.24** correct on average. The calls come from 12 instruments over seven dates. Five dates have a nonzero advantage over the exchange baseline. All five favor the sound forecast. Flipping whole date effects gives one equally favorable arrangement in 32.

A second forecast asks only whether the tag was already descending at least 0.9 m/s before the call. It gets **43 of 45** right. Both forecasts were right on 40 trips. Their five disagreements all come from two days.

| Date | Sound alone right | Movement alone right | Rows in the dialogue CSV |
| --- | ---: | ---: | --- |
| 2 March 2015 | 1 | 2 | 232, 514, 1197 |
| 31 March 2015 | 1 | 1 | 2472, 2552 |

These are the trips a critic should examine first. A large raw association leaves little information about whether the sound adds anything once the animal's motion is known.

## Later dates (held test)

We applied the same rule unchanged to the six later dialogue dates (1 April 2015 to 13 May 2016). None of them was used to choose the rule. Before any later event was computed, the selection code was checked on the development tags. It reproduced every count above, and 44 of the 45 manifest rows with identical decisions. Five later dates produced eligible trips.

| First to fifth click | Away at least 20 min | Back sooner |
| --- | ---: | ---: |
| Under 0.5 s | **9** | 0 |
| At least 0.5 s | **2** | 3 |

The sound forecast was right on **12 of 14** trips, with a one-sided Fisher p of 0.027. The frozen criteria required a difference of at least 0.50 in the share away (it was 0.60), at least 80 % correct and p ≤ 0.05. All three passed, so the rule **held**.

Movement still ties it. Earlier descent at 0.9 m/s or faster was also right on 12 of 14 trips. Of the four disagreements, each forecast won two. The two trips the sound won had descent speeds of 0.86 and 0.82 m/s, just under the cutoff. After seeing the result, any speed cutoff from 0.5 to 0.8 m/s gets all 14 right. Pooled over both samples, the one fast opening made at a descent below 0.5 m/s was followed by a quick return.

The result leans on 1 April 2015, which supplies 7 of the 14 trips. Without that date the sample is too small for a verdict (7 trips). On that date, two pairs of trips by the two tagged whales are the same descents, 13 s and 49 s apart. Counting each joint descent once leaves 12 trips: 7 of 7 against 2 of 5, p 0.045. The later dates had been used for [F04](../theories/failed/dive-state.md) and other questions, but not for this outcome.

[Plan](../experiments/w02-later-plan.md) · [replay](../experiments/README.md#w02-on-the-later-dates) · @aklto · PR pending (local branch `w02-later-dates`).

## How we read the tag

- Use the development dates and usable tag-wearer assignments with at least five clicks. Exclude ambiguous duplicate assignments and conflicting click times. An excursion runs between sustained visits to the shallow band. Require at least 20 minutes plus five seconds of future coverage.
- Use the trailing median of five 10 Hz pressure samples. Estimate descent speed from the change between six seconds and one second before the first click. Pressure increases with depth.
- The [event manifest](../experiments/dive-events.csv) fixes the 45 selected calls. Row numbers include the header as row one. The [replay](../experiments/README.md#dive-forecasts) reconstructs all three decisions on these rows. It leaves the original call selection fixed.

The half-second rule and the 20-minute horizon were specified after earlier explorations of these dates. The longest short trip had 13.43 minutes remaining and the shortest long trip 36.44 minutes. A wide range of cutoffs would separate them. There is no basis for a precise time message. Repeated tags may capture the same exchange, and a tag label can misidentify the caller.

**Caller check.** A later [voice marker audit](../theories/current/voice-marker.md) found that rows 2100 and 2152 (31 March 2015) have a pulse interval closer to another whale's than to the labelled wearer's usual value, in both tag views. This is evidence of a possible caller mismatch, not proof. As a sensitivity analysis, without them the sound forecast is 40/43 and movement 41/43. Eight of the 45 rows could not be checked: six are missing from the IPI table and two come from a tag with too few codas for a signature.

[Sharma et al. dialogue records](../SOURCES.md#s01-dominica-dialogues) · [Jacobs et al. sensor data](../SOURCES.md#s06-depth-and-posture) · [The posture counterexample](../theories/failed/descent-command.md) · [How to test for a listener response](../theories/current/dive-intention.md)

[Opening replay and two-row sensitivity](../experiments/source-replay.md) · [#139](https://github.com/DenisSergeevitch/whales2human/pull/139). Excluding the two candidate disputes in #71 leaves sound at 40/43 and movement at 41/43. Caller identity remains uncertain.
