# NEW · Do different role labels arrive from different directions?

[@gulldan](https://github.com/gulldan) · builds on [PR #81](https://github.com/DenisSergeevitch/whales2human/pull/81) and its [two-tag check](two-tag-order.md) · related [#21](https://github.com/DenisSergeevitch/whales2human/pull/21), [#35](https://github.com/DenisSergeevitch/whales2human/pull/35), [#66](https://github.com/DenisSergeevitch/whales2human/pull/66), [#71](https://github.com/DenisSergeevitch/whales2human/pull/71), [#297](https://github.com/DenisSergeevitch/whales2human/pull/297)

**Status: plan only. Nothing below has been counted.** This page was committed before the script existed. The result will be added under the plan and the plan revision stays in history.

## Why ask

Nearly every test here trusts the `Whale` column of the [dialogue table](../../SOURCES.md#s01-dominica-dialogues) to say that two calls came from two animals. On five dates two tags recorded the same calls. The same call reaches the two tags at slightly different times. That **arrival difference** depends on where the sound came from. It is a physical label that owes nothing to the annotators' role numbers.

- **If a role is one animal at one place**, two calls with the same role should have nearly the same arrival difference, and calls with different roles should often differ.
- **If roles pool or split animals**, role contrast will not predict arrival contrast.

An arrival difference marks a direction, more exactly a difference in path length to the two tags. It does not name a whale. **Equal arrival differences do not prove one animal.** Two animals can lie at the same path difference, and tags close together make every source look alike. Unequal differences show two source positions only if both paths are direct and the marks are right.

## What kind of test this is

**Exploratory.** A retrospective audit of labels, with no recipient, behavior, forecast or horizon. It uses recordings this track has already examined and adds no independent encounter.

Already seen before this plan:

- The 37 close pairs of [PR #81](https://github.com/DenisSergeevitch/whales2human/pull/81). Both tags gave different roles in all 37. The two lags agreed within 1 ms in 30.
- An earlier working session for the same owner printed the arrival difference of **every shared call**, per recording, with its role on each tag. No share, threshold or null below was computed from that listing, but the rule was written knowing the 30 of 37.
- The exploratory note in [#297](https://github.com/DenisSergeevitch/whales2human/pull/297) that calls credited to opposite wearers reached the tags with almost the same delay.
- For this plan only column names, recording identifiers, role value counts and the number of decimals in the start times were read.

Thresholds come from earlier pages and were not tuned: 2 ms is the source screen of #81, 10 s the reply window of [#35](https://github.com/DenisSergeevitch/whales2human/pull/35).

## Rules fixed now

**Input.** [S01](../../SOURCES.md#s01-dominica-dialogues) at SHA-256 `1856c8bf…5da2`. Row numbers count the header as row one. Tag is the first six characters of `REC`. Role is `Whale`, start is `TsTo`, gaps are `ICI1` to `ICI(nClicks−1)`.

**Shared calls**, exactly as `load()` and `copies()` in [two_tag_order.py](../../experiments/two_tag_order.py). For two tags with the same three-digit day code, A first in alphabetical order:

1. A candidate is a row on A and a row on B with the same number of clicks, at least four, and every gap differing by less than 1 ms.
2. Round start B minus start A to the nearest second for every candidate. The offset is the most frequent value. Require five candidates there.
3. Keep candidates within 1.5 s of the offset. Drop any whose A row or B row occurs in more than one kept candidate.
4. Each remaining candidate is one shared call. Its arrival difference is `d` = start B − start A − offset. The two views count once.

**Recording.** The pair of full `REC` values of a shared call, one per tag. The absolute `d` jumps between files, so calls are compared only inside one recording.

**Qualifying pair.** Two shared calls of one recording whose starts on A are at most **10 s** apart. Excluded as a possible second path: equal click counts, every gap on A within 2 ms and starts on A within 1.5 s.

**Arrival contrast.** |d₁ − d₂| rounded to 0.1 ms, the resolution of the tabulated starts. A pair is **separated** above **2.0 ms**, about 3 m of path difference.

**Role contrast.** Role numbers are local to a tag, so compare them tag by tag. **Different**: the roles differ on A and on B. **Same**: equal on both. **Mixed**: the tags disagree. Mixed pairs are counted and shown but enter neither share.

**No contrast.** A recording with no separated pair of any kind cannot tell anything. Its tags are too close together, or its sources lie at one path difference. These recordings are counted and reported. The primary score uses the others, called informative.

**Score.** Over informative recordings pooled, **D** = separated ÷ all different-role pairs, **S** = the same for same-role pairs, **G = D − S**. Also by date, by recording, and for the three development dates (2014-04-29, 2015-03-19, 2015-03-31) and the two [already spent](../../experiments/README.md#which-recordings-count) later dates (2015-04-01, 2016-05-12) separately. Nothing is fitted.

**Null.** Inside each recording, shuffle which shared call carries which pair of labels (role on A, role on B), keeping every start and every `d`. This keeps each recording's rhythm, its label counts and the agreement between tags. The set of informative recordings does not depend on labels and stays fixed. 10,000 shuffles, `random.Random(20261221)`. p = (1 + shuffles with G at least the observed) ÷ 10,001. A shuffle that empties a group counts as at least the observed. Report the null mean of D beside D.

## Decision

| Verdict | Requires |
| --- | --- |
| **Roles track arrival difference** | G ≥ 0.20, p < 0.01, and G > 0 on every date with at least 10 pairs of each kind, with at least two such dates |
| **Roles do not track arrival difference** | G < 0.10 and p > 0.05, at least 10% of all qualifying pairs in informative recordings separated, G < 0.10 after leaving out each date in turn, and informative recordings on at least two dates |
| **Inconclusive** | Anything else. Always when fewer than 20 different-role or 20 same-role pairs sit in informative recordings |

Neither conclusive verdict is allowed if more than 10% of shared calls have click-by-click arrival differences spanning over 1 ms. For each click take its time on B minus its time on A, with click times built from the start and the gaps. The span is the largest minus the smallest of these in one call. Above that share the marks are too coarse for a 2 ms rule.

**What counts against the idea that a role is one place:** a same-role pair separated by more than 2 ms inside 10 s. Every such pair will be listed with its source rows. **What cannot count:** a different-role pair with equal arrival differences, for the reason above. Only the shares against the shuffle speak to that.

**Strongest rival for a null result:** geometry. With tags a few metres apart no label could separate. The no-contrast count and the 10% rule address it. **Second rival:** one animal's own calls are further apart in time than two animals' calls, so slow drift of `d` would raise S. The time bands below address it. Drift pushes against a positive result, so it cannot create one.

## Planned checks, reported whatever they show

1. Thresholds 1 ms and 5 ms. Windows 1.5 s, 5 s and 30 s.
2. Bands of separation on A: under 2 s, 2 to 5 s, 5 to 10 s.
3. Adjacent calls only, with no other shared call of that recording starting between them on A.
4. `d` from the median over clicks of click time B minus click time A, minus the offset.
5. The looser copy rule of #81: 2 ms, ambiguous rows resolved best match first.
6. Rotation instead of shuffle: move each recording's label sequence along its calls by a random step.
7. Each date left out. All recordings, including those with no contrast.
8. Pairs where neither call has role 1 on either tag, since a wearer's own call is the easiest to separate.

These checks cannot change the verdict. A changed rule after counting will be labelled as such and the planned count kept.

## Checking and repeating

One standard-library script will reuse `load()` and `copies()`, print the counts by date and by recording and check a small committed table of counts per recording. A second implementation written from this page alone, without reading the script, will list every qualifying pair with its contrast and labels. The two lists will be compared pair by pair. Both check arithmetic on the same annotations. Neither is a replication.

A positive or a negative answer here would describe five dates near Dominica annotated by one team. The next decisive evidence is independent localization of the same calls on an array.
