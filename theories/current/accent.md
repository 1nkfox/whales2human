# T-NNNN · Does the accent of a clan carry over from short calls to long ones?

**Yes, in seven Pacific clans.** An accent shows in every word, also in one you never heard from that speaker. A clan that is fast in calls of one length is fast in calls of other lengths (r = +.75, p = .002). The same holds for how it stretches the last gap (+.64, p = .004) and the first (+.59, p = .006). A program that knows a clan only by calls of other lengths, from other days, names it in **74% of tries, chance is 14%**. Among family units of one clan off Dominica nothing like that is shown.

**This test was not blind.** The plan was written before the score, but our check of sensitivity gave the answer away before the plan was committed. See [below](#not-blind).

2026-12-22 · exploratory, one ocean · @boris-timofeenko · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · follows [T-1685](https://github.com/DenisSergeevitch/whales2human/pull/1685) · [Plan](../../experiments/accent/plan.md) in [61abe6f](https://github.com/boris-timofeenko/whales2human/commit/61abe6fb5c6bda1d0e6de5dceee86bb6cf5ae625) · [Output](../../experiments/accent/results/)

## Why ask

[T-1685](https://github.com/DenisSergeevitch/whales2human/pull/1685) found that the calls of one clan with the same number of clicks resemble each other. That could be a list of like calls, learned one by one. Or it could be a manner of clicking that shapes every call. A manner must carry over to lengths that were not used to learn it. Then a whale could place a stranger by a call it has never heard before.

## Result

Calls of 4 to 10 clicks. The dates of every clan are split into two halves that share no day. The value of a clan at one number of clicks in half A is compared with its value at *another* number of clicks in half B. The comparison gives the clans of half B each other's names, all 5,040 orders. So clans are the unit, and seven are few.

| | From one length to another | One-sided p | Ceiling: same length |
| --- | ---: | ---: | ---: |
| **Pacific, 7 clans.** Speed | **+.75** | **.0024** | +.90 |
| Last gap against the others | **+.64** | **.0036** | +.81 |
| First gap against the others | **+.59** | **.0060** | +.78 |
| **Dominica, 8 units of clan EC1.** Speed | +.18 | .075 | +.33 |
| Last gap | +.11 | .12 | +.49 |
| First gap | +.08 | .17 | +.44 |

The limit was .0167 in the Pacific and .05 off Dominica. By the rule of the plan this is a **lead**, since the second test did not pass. But the second test asks another thing, whether *families inside one clan* have accents. Its answer is "not shown", with a weak lean.

A second program guesses the clan of half B at one length from all other lengths of half A.

| REG | RI | SI | PO | PALI | FP | SH | All | Chance |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 87% | 89% | 84% | 75% | 65% | 62% | 55% | **74%** | 14% |

For the units off Dominica it is 24% against 12%.

## Is it the clan, or the place and the crew?

Looked at after the scores.

| | Speed | Last gap | First gap |
| --- | --- | --- | --- |
| Galápagos only, where all seven clans were met | +.63, p = .009 | +.46, p = .019 | +.28, p = .049 |
| Half A from Galápagos, half B from the rest of the ocean | +.63, p = .017 | +.47, p = .039 | +.38, p = .022 |
| Without Plus-One, Regular and Palindrome, 4 clans | +.81, p = .04 | +.58, p = .08 | +.20, p = .17 |

One place, or one crew, does not explain it, and the accent learned off Galápagos is found again in the rest of the Pacific. Three clans carry names that describe a rhythm. Without them speed still carries over, though four clans allow only 24 orders.

## Not blind

We wrote the plan and the program, then ran planted sets to see what the test could find. The last planted set used "100% of the true values". That is the real data. It passed for all Pacific measures and for none off Dominica, so we knew the outcome before the commit. Nothing was changed after it. A reader should still treat this as an exploratory finding. The checks of place were chosen later.

## What it means

- **The sound of any call holds the clan.** That fits calls as a badge. It does not show that whales listen for it.
- **The accent belongs to the clan and not clearly to the family.** Within one clan, length for length, units differ (+.33 to +.49 at the same length), but we do not see those differences carry over.
- **For this project:** speed and end gaps of one clan are not independent from length to length. A test that pools clans can find links between lengths that come from the clan alone. Compare within clans.

## What to test next

Frozen now for data that nobody here has scored: in another ocean with four clans or more, the speed of a clan at one number of clicks correlates with its speed at others on other days, r above +.4. The Atlantic catalogues would do.

## Limits

- Seven clans, one ocean, one catalogue.
- Clans were named by the types that groups share. That sorts groups with like calls together at each length. It does not by itself make a clan that is fast at 4 clicks fast at 7.
- Clans were met in different years, with different recorders. The Galápagos rows span 1978 to 2014.
- S02 has served many other questions here.
