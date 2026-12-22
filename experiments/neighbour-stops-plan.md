# Plan · When one whale stops hunting, do its neighbours stop too?

Question and stop rules, pushed before any stop was counted. Exact definitions and the scorer follow in this file, before scoring.

## Question

A hunting sperm whale clicks about twice a second. Its neighbours can probably hear when it falls silent. [T-1229](../theories/current/companion-stop.md) found on two-tag recordings that the other whale then ends its hunt perhaps a minute sooner. [T-1328](../theories/current/silence-or-schedule.md) could not tell that from a shared schedule. Both had few cases.

**In a group followed by direction, does one whale's silence predict that a neighbour falls silent within five minutes?** This is a next move other than a call, in recordings that share nothing with the tags.

## Data

The tracks of [T-1171](../theories/current/side-by-side.md) in [beat-pace-trains.txt](beat-pace-trains.txt): three groups off Hawaii in 2017 ([S08](../SOURCES.md#s08-hawaiian-array)), up to 16 whales at once. T-1171 used them for pace and beat. Nobody has looked at when tracks end relative to each other.

## What would change the answer

Neighbours fall silent clearly more often in the five minutes after one whale's silence than at other times of the same encounter. That would be a forecast of a move, even if a shared schedule is the reason.

## Stop rules

1. **Too few.** A stop counts only if the whale was followed for at least five minutes, nothing is heard from its direction for the next five, and at least two other whales are heard meanwhile. Fewer than 30 such stops: no score.
2. **Too weak.** If a doubling of the neighbours' stops would be missed in more than one of five simulated data sets: no score.
3. **Made by the recording.** If whales that never heard each other also stop together, in recordings added to themselves with a time shift: no claim.
4. **One score.** No second cut of these recordings, whatever it says.
