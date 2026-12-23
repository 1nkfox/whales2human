# T-1985 · Do sperm whales open a conversation with a long call?

**Off Dominica yes, and no sign of it in other seas.** On tags of 2014 to 2016 the first call of an exchange has 1.3 clicks more than the calls that follow. We foretold the same for recordings from the Mediterranean, another clan. **That failed:** −0.14 clicks (95% from −0.28 to +0.01, p = .96). So it is no rule of the species. It did come back off Dominica on two days of 2018 that had no part in the idea (+1.3 clicks, p = .036), but those had no vote. What stays is a lead on how the whales of one clan begin to talk.

2026-12-23 · planned vote failed, lead for one clan · @boris-timofeenko · [#1985](https://github.com/DenisSergeevitch/whales2human/pull/1985) · [Plan and power](../../experiments/long-hello/plan.md) in [eb47114](https://github.com/boris-timofeenko/whales2human/commit/eb47114755e947591db62dd5b8796a9d60c562e2), after the look at Dominica and before the other sets · [Output](../../experiments/long-hello/results/)

## The vote and the sets beside it

The number of clicks of the first call less the mean of the others, in each unit with 6 calls or more. Chance: the calls of the unit dealt anew.

| | Unit | Units, dates | First call | One-sided p |
| --- | --- | ---: | ---: | ---: |
| **The vote: Mediterranean** | file | 230, 83 | **−0.14 (−0.28 to +0.01)** | **.96** |
| Pacific, no vote | day of a group | 189 | −0.24 (−0.58 to +0.15) | .93 |
| Dominica 2018, no vote | worksheet | 26, 2 | +1.33, both dates above zero | .036 |

A quarter of a click would have been found in 82% of made-up sets of the Mediterranean. A second program without shared code gives the same for both seas (z −1.3 in each).

**The failure has two readings,** and the plan said so before. Either it is a habit of Dominica, or files do not begin where conversations begin. The tables of the other seas hold no times, so the start of an exchange cannot be seen there. For a day of the Pacific this is nearly sure to thin out any effect.

## The look at Dominica

An exchange is a run of calls of any whale without a silence of 60 s, 6 calls or more: 104 on 14 dates. This is where the idea came from, so its p is no test (`look.py`).

| | First call | p |
| --- | ---: | ---: |
| All exchanges | +1.27 | .0002 |
| Clicks above 10 counted as 10 | +0.85 | .0002 |
| A silence of 30 s or of 120 s ends an exchange | +1.22, +1.34 | .0002 |
| Without calls one click longer than the usual one | +1.23 | .0002 |
| Only calls of the side that began, wearer or other | +1.21 | .0002 |
| The last call in place of the first | +0.31 | .09 |

- **It is clearest on the way down.** Of 34 exchanges that begin while the wearer goes down 9 open with 8R and 7 with 9i. Among the later calls these types make 4% and 3%, and 5R1 takes over ([#1947](https://github.com/DenisSergeevitch/whales2human/pull/1947)). It is +1.6 clicks there, on 10 of 14 dates.
- **Near the surface** 10 of 52 open with 10i, which makes 5% of the later calls. By dates that is less even, 5 of 10.
- **On the way up** there is nothing (−0.1, 16 exchanges).

## What was known

- [Sharma and colleagues (2024)](https://doi.org/10.1038/s41467-024-47221-8) found that calls with one click more than their neighbours are commoner at the start of a whale's sequence, and at its end too. Same clan, and in part the same tags. Here it is whole long types, across callers, and it stays when such calls are left out.
- [Weilgart and Whitehead (1993)](https://doi.org/10.1139/z93-098) saw calls of five clicks open exchanges off the Galápagos (summary only read). That speaks against long calls first as a common rule, as does our vote.
- We found nobody who had set the number of clicks against the place in an exchange. The full texts of 1993 and of Schulz and colleagues (2008) were not open to us.

## What it may mean

A listener could tell from a long call that a conversation begins. A long call may carry farther in the sense that some of its clicks get through, or say more of who calls. Nothing here tests that, and no listener was looked at.

**Next decisive test.** Tags of the same clan from other years with times of all calls. Frozen: first call of an exchange as defined here, at least 30 exchanges on 5 dates, longer than the others with one-sided p < .025, dates as units. And one clan elsewhere with times, for the rule.

## Limits

- One clan. 2018 gives two dates, and its worksheets were cut around calls by others.
- A tag hears whales near it. An exchange may have begun before, out of its hearing.
- At the start of a dive usual clicks set in, and a run of them could be marked as a call. It is not so here: 8 of the 10 opening calls of 8R have gaps near 0.05 s, very even, where usual clicks come at 0.5 s. All 8 of 9i and 11 of 10i are as fast.
- Two tags of one day may hear the same exchange, and it then counts twice. The dates take care of that, 10 of 14 above zero.
- The slow power run for the Pacific was stopped after three of four lines.

## What to preserve

- Test a pattern of one clan on another before giving it to the species. This is the third from Dominica that did not travel.
- The place in the exchange belongs in models of the next call.

## Credit

Mediterranean: [S782M](../../SOURCES.md#s782m-mediterranean-dialects). Pacific: [S02](../../SOURCES.md#s02-pacific-codas). Dominica: [S19A](../../SOURCES.md#s19a-retagged-deployment), [S04](../../SOURCES.md#s04-may-recordings), [S06](../../SOURCES.md#s06-depth-and-posture), with the Dominica Sperm Whale Project and Project CETI. An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
