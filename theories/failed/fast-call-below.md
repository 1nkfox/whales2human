# T-2084 · After a fast start the caller goes or stays below the boat

**The forecast failed. After a fast start the caller was below the boat's hydrophone 10 to 60 s later on 6 of 11 trips, after a slower start on 4 of 8 (one-sided p .61).** The bar was two thirds against one third. No progress check moves.

[W02](../../discoveries/dive.md) says: when the first five clicks of a call take less than 0.5 s, the caller stays down long. We asked the same of 24 recordings made from a boat off Dominica in February and March 2023 ([S62R](../../SOURCES.md#s62r-remote-codas)), of whales without a tag. The echo from the sea surface says whether the caller is well below the hydrophone. The [plan](../../experiments/fast-call-below/plan.md) with all rules was [public](https://github.com/DenisSergeevitch/whales2human/commit/bc8438273da4e43a428d40dcaff9d766fc3dcab7) before we read any echo of these recordings.

## Result

| | Fast start, below | Slower start, below | One-sided p |
| --- | ---: | ---: | ---: |
| **Trips, as planned** | **6 of 11** | **4 of 8** | **.61** |
| Recordings | 7 of 12 | 4 of 11 | .26 |
| Trips on days with both starts | 2 of 5 | 2 of 4 | |
| With the three recordings beside an opened one | 7 of 14 | 4 of 8 | .67 |
| Third call, where the first three start alike | 4 of 6 | 2 of 5 | .39 |

[Our program](../../experiments/fast-call-below/score.txt) ran once. A [second program](../../experiments/fast-call-below/second.txt), written by another agent from the text of the plan alone, finds the same 19 trips with the same outcomes. It also tried seven other readings of the text, among them ignoring the shrinking delay and starting the search for the echo at 5 or 8 ms. None changes the count. Over all calls the two programs differ by one call in `223` and one in `225`.

One recording, `181`, has no call that could be judged.

## What went against the rule

- **Fast, but not below:** `070`, `184`, `205`, `213`, `239`. In `184` and `205` the caller was below when it called and was no longer read there at its last call within a minute.
- **Slower, but below:** `109`, `116`, `192`, `221`. In `116` and `221` the caller was not below when it called and was read there at its last call within a minute.
- **Within long recordings the start says little.** In `225` 11 of 12 fast calls and 21 of 22 slower ones were followed by *below*. In `222` to `224` it was 2 of 54 and 8 of 231.
- **Where the caller already was forecast better than how it called:** right in 17 of 23 recordings, against 14 for the start.

## What this shows and what it does not

- **It does not refute the tie on tags.** The plan gave the test a chance of .37 to .70 to pass if the tie is as strong here as there. The echo shows an angle, not a depth. A whale that dives and swims away from the boat is read as not below. That may be so in `184` and `205`, but we cannot check it, and they count as misses.
- **It does weaken the rule as something to use at sea.** Next to a boat, a fast start did not tell where the caller would be a minute later.
- The caller is known by its pulse interval only, and people chose when to start each recording.
- [T-2054](https://github.com/DenisSergeevitch/whales2human/pull/2054) tested the same rule on tags of May 2018. It held by the words of its plan, 5 of 5 against 1 of 6, and missed by its program. The two results have to be read together.

## What to keep

The reading of the echo. Seen from a boat, *under* or *not under* holds nearly throughout a recording, and in `157` the delay grew call by call as the whale sank. Two programs agree on every trip. All public S62R recordings are now used for this question.

**Next:** depth itself, from a tag or from two receivers at different depths, on dates nobody has scored. The rule fails there if callers sink as often after slower starts as after fast ones.
