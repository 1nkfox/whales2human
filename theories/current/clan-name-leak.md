# T-2419 · Is the accent of a clan made by naming days from their own calls?

**Undecided by the rule we fixed in advance.** Some Pacific sperm whale clans click fast and some click slowly, in short calls and in long ones alike. [T-1709](accent.md) called this an accent. But each recording day got its clan name from the calls of that same day. When we name the days by rhythm alone, with speed taken out, the link falls from **+.73 to +.41** (p = .027). We had asked for at least +.49 to say that the accent stands.

**The test of T-1709 cannot settle this.** Made-up whales that have no clans pass it in 100 of 100 trials, with r = +.72. The reported value is +.75.

**The naming alone probably does not explain the whole link.** That is our reading of checks made after the score. Rhythm alone gives back the published name for 79% of days. If speed had made most names, it could not.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2419](https://github.com/DenisSergeevitch/whales2human/pull/2419) · 23 December 2026 · [plan, public before the score](https://github.com/NikitaZhidkov/whales2human/blob/d4409c11f5b507fd73d4bf95b84cdbbd293517fe/experiments/clan-name-leak/plan.md) · [output](../../experiments/clan-name-leak/output.txt) · [later checks](../../experiments/clan-name-leak/after-output.txt)

## The rival

A *coda* is a short call of a few clicks. A *clan* is a large set of whale families that use the same codas. In the [Pacific table](../../SOURCES.md#s02-pacific-codas) all calls of one day form one repertoire, and days with like repertoires share a clan name ([Hersh and colleagues 2022](https://doi.org/10.1073/pnas.2201692119)). The kinds of coda are sorted by the gaps between clicks, so speed counts.

Suppose whales simply click faster on some days, whatever the clan. Fast days then look alike, are put together and get one name. This "clan" is fast in short and long calls, in any two halves of its days.

The page of T-1709 says that a slow day "cannot make the link", because its two halves share no date. That is not right when the name comes from the day itself. Its later tests, inside shared kinds of coda and across decades, do not remove this either.

## Result

191 days could be scored, 7 clans, 18,953 calls. r says how well the speed of a clan at one number of clicks tells its speed at another, between halves that share no year. Speed is taken relative to other calls of the same rhythm.

| Clan names | r | Reach of chance around it | One-sided p |
| --- | ---: | --- | ---: |
| T-1709 as it was | +.75 | | .003 |
| Published names, our stricter version | +.73 | +.18 to +1.29 | .003 |
| **Names from rhythm alone, planned** | **+.41** | +.05 to +.78 | **.027** |

| Verdict | Needed | Found |
| --- | --- | --- |
| Accent stands | p < .05 and r at least two thirds of +.73, so +.49 | p = .027, r = +.41 |
| Accent falls | p ≥ .05, and r plus its reach below +.37 | not met |
| **Undecided** | anything else | **this one** |

With a true accent and correct names, made-up whales gave "stands" in 69 to 79% of trials at the sizes that fit. Without any accent they gave it in at most 5%.

Every day under both names. Rows are the published names.

| | FP | PALI | PO | REG | RI | SH | SI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FP | **16** | 1 | 2 | 0 | 4 | 2 | 2 |
| PALI | 0 | **14** | 1 | 0 | 0 | 0 | 0 |
| PO | 0 | 0 | **15** | 0 | 0 | 0 | 0 |
| REG | 0 | 0 | 0 | **50** | 0 | 0 | 0 |
| RI | 2 | 0 | 2 | 0 | **12** | 2 | 1 |
| SH | 2 | 2 | 2 | 8 | 11 | **23** | 4 |
| SI | 0 | 0 | 0 | 0 | 0 | 1 | **15** |

The Short clan (SH) is the exception: its rhythms give back its name on 23 of 52 days.

## Trying to break it, both ways

All of this was chosen after the score.

**Can the naming make +.73 when most names are right?** We gave made-up clans their own rhythms and no accent, and let speed name a part of the days.

| Days named by speed | r with these names | Reaches +.73 | Days whose rhythm gives the same name |
| --- | ---: | ---: | ---: |
| 10% | +.23 to +.24 | 0% | 72% |
| 20% | +.36 to +.42 | 0 to 3% | 65 to 66% |
| 30% | +.50 to +.60 | 0 to 13% | 57 to 59% |
| 50% | +.67 to +.76 | 33 to 58% | 44 to 45% |
| Real table | +.73 | | 79% |

To make the full link, speed would have to name about half of the days. Then rhythm would not agree on 79% of them. So the naming may have raised the link and is unlikely to be all of it. This rests on made-up clans, whose rhythms may be more or less distinct than real ones.

**Does the answer depend on how finely rhythms are sorted? Yes.** The plan used five kinds of rhythm for each number of clicks. Three random starts each:

| Kinds | Published names | Names from rhythm | p | Would be |
| --- | ---: | ---: | --- | --- |
| 3 | +.73 to +.75 | +.26 to +.29 | .06 to .09 | undecided |
| **5, planned** | +.73 to +.75 | +.33 to +.47 | .02 to .03 | undecided |
| 8 | +.73 to +.76 | +.59 to +.62 | .004 to .005 | stands |
| 12 | +.75 to +.77 | +.57 to +.61 | .004 to .007 | stands |

Finer kinds favour the accent, and with 8 kinds made-up whales without an accent still "stand" in at most 5% of trials. We do not change the verdict for this. We saw the answer first.

**Is it one clan?** Without any one clan r stays between +.33 and +.51. Without PALI p is .07.

**Is the new name really free of speed? Not fully.** Inside one published clan, the rhythms of a day tell a little of its speed (correlation +.23, against +.02 when speeds are shuffled, p = .02). So names from rhythm can still carry some speed. In made-up whales without clans and with a strong tie of this sort, names from rhythm gave +.43.

**Second program.** It names days by the most alike calls and uses ranks. It gives +.39 (p = .09) with the published names and +.23 (p = .13) with names from rhythm. It is weak: in tests it found an accent of 20% in 2 of 10 trials. It neither supports nor contradicts.

## What to keep

- Do not cite the Pacific r of +.75, or the 74% of clans named right, as free of the naming. We did not score the 74% again.
- The better evidence for an accent is T-1709's Caribbean test. Its groups are families, not named from the calls: +.75, and +.48 without clan EC1. This rival does not touch it.
- Any test here that predicts speed, rhythm or style from the Pacific clan names has the same problem. [#1719](https://github.com/DenisSergeevitch/whales2human/pull/1719) and [#1980](https://github.com/DenisSergeevitch/whales2human/pull/1980) predict speed from them. We did not redo these.

## What would settle it

Clan names that come from the whales, not from the calls: photographs of the same families on different days off Galápagos. With such names for the days in this table, the test of T-1709 could be run as it is.

## Limits

- The recordings were used before, by T-1709 and others. No new encounters.
- Seven clans are few, and one of them, SH, is not found again by rhythm.
- The plan counted 191 days. The table holds 194. Three have no number of clicks with three calls and could get a name but no score.
- The published names also help to describe each clan's rhythms. They come from days of other years than the day being named.
- This says nothing on whether whales notice an accent, or whether clans are real.
- We read the method paper through a fetch tool that quoted it, not its supplement.

Data: Taylor A. Hersh, Shane Gero, Luke Rendell, Maurício Cantor, Lindy Weilgart and colleagues, [OSF](https://osf.io/ae6pd/), no separate licence stated, not copied here.
