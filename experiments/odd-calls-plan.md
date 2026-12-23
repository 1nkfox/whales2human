# Plan: does an unfamiliar call come back the same day?

@makifag with Claude Opus 5.6 · 23 December 2026 · written before any repeat was counted

## Why

Many calls look like nothing else in the catalogue. They may be slips of the whale, errors of marking, or real calls that we have heard too little. Catalogues put them aside. [T-1682](https://github.com/DenisSergeevitch/whales2human/pull/1682) asked whether rare types are common ones with a missed click. [T-1794](../theories/failed/slips.md) asked whether a whale breaks a call off and starts again. Here: a slip should not be repeated, a real call should.

[T-2020](https://github.com/DenisSergeevitch/whales2human/pull/2020) found that near-identical calls share a date more often than chance over all calls. So some clustering by day is expected. The question is whether slips of the calls of that day are enough to make it for the unfamiliar ones.

**Seen before writing:** only how many calls are unfamiliar at four limits (3,476 of 19,427 at .15).

## Data

[S02](../SOURCES.md#s02-pacific-codas), dated calls of 4 to 10 clicks. All gaps positive. Clans as named, calls without a clan form an eighth group that does not vote.

## Definitions

- **Alike:** the same number of clicks and no gap differs by more than 15% of the mean gap of the two calls.
- **Unfamiliar:** all dates of the table are put in order and dealt in turn into two halves. A call is unfamiliar if nothing in the other half is like it, in any clan. Neighbouring days fall in different halves, so a form that a group uses for days is familiar.
- **Twin:** another unfamiliar call alike, of the same clan, place and date. If no gap differs by more than 2 ms it does not count, since it may be one call listed twice.
- **Measure:** the share of unfamiliar calls with a twin.

## Three rivals

1. **Slips.** Each unfamiliar call is replaced by a slip: a familiar call with the same number of clicks from the same clan, place and day (or, if there is none, any day of the clan) whose gaps are each multiplied by a random factor. The spread of the factor grows from 10% in steps of 5% until the result is unfamiliar. 200 worlds.
2. **Chance of days.** Dates are shuffled among unfamiliar calls of one clan, place and number of clicks. 1,000 times. Also inside one year.
3. **A missed or added click.** An unfamiliar call is explained if removing one click from it, or from a familiar call of the same clan, place and day, makes the two alike. All explained calls are taken out before the main score. This takes out too many, not too few.

## Reading, fixed now

After removal of explained calls:

- **Real calls among them:** the share with a twin is above all 200 slip worlds and all but 1% of shuffles, at least 10 points above the mean of the slip worlds, and above that mean in 5 of 7 clans or more.
- **Slips are enough:** the share is not above 95% of slip worlds.
- Otherwise **a small excess, undecided**.

**Can it see them?** In worlds of slips, 30% of the unfamiliar calls are made copies of another one of the day (5% wobble in each gap). The first reading should come out in 80% of 50 such worlds.

## Second table and named callers

The same score on [S01](../SOURCES.md#s01-dominica-dialogues) `DominicaCodas.csv`, with unit in the role of place and no vote of clans. Reported beside the main one. There, for twins with two named callers: how often are they one whale, against names shuffled among the named calls of the unit and day? This tells personal forms from shared ones and decides nothing.

Limits .10 and .20 are reported and decide nothing. A second program without shared code recomputes the shares and the shuffles.
