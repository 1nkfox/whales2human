# T-NNNN · Do sperm whales of three oceans share their rhythms?

**They share an outline. Shared separate rhythms are not shown.** Calls from the Pacific, the Caribbean and the Mediterranean are far more alike in rhythm than chance allows, with speed taken out (p = .00025, all four frozen tests passed). But when we tried to break this, one plain thing explained most of it. **In all three seas calls tend to slow down, and the last gap is the longest**: 1.9 to 4.8 times as often as chance in the two Mediterranean dialects, all seven Pacific clans and both named Caribbean clans. People lengthen the end of a phrase in speech and music. So our rule said "shared rhythms", and we claim less than the rule allows.

2026-12-23 · planned test, then exploration · @boris-timofeenko · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · [Plan](../../experiments/rhythm-universals/plan.md) in [e91a5bf](https://github.com/boris-timofeenko/whales2human/commit/e91a5bf29c12e8d918063f375996ed6fa3eda567), before the rhythms of two seas were compared · [Output](../../experiments/rhythm-universals/results/)

## Why ask

People in 15 countries favor a few rhythms, and some are the same everywhere ([Jacoby and colleagues 2024](https://doi.org/10.1038/s41562-023-01800-9)). Whale clans have dialects. If learning alone made the rhythms, clans that never meet should have rhythms of their own. What all of them share needs another reason.

## The planned test

A rhythm is the logarithm of the gaps of a call minus their mean. Closeness says how densely the calls of one sea lie around the calls of another. For chance every sea is turned at random about the even rhythm. That keeps how uneven its calls are and how they cluster, and loses only which rhythms they are.

| | Any turn | Straight trend kept in place |
| --- | --- | --- |
| All calls of 5 to 8 clicks | +11.2 sd, p = .00025 | +7.9 sd, p = .00025 |
| Without calls like an even one with a lost click | +11.2 sd, p = .00025 | +6.8 sd, p = .00025 |

The *sd* are those of the turned sets. In 4,000 turns none was as close. The second program compares which gap is the longest and which the shortest: overlap .82, .45 with the places renamed, p = .00005.

## Trying to break it

Chosen after the score.

**One smooth heap passes too.** We replaced every sea by a single smooth heap with the same mean and spread. It has no separate rhythms at all. It should have failed, and it did not.

| Kept in place while the rest is turned | Real calls | One heap for each sea |
| --- | ---: | ---: |
| Nothing | +10.6 sd | +9.9 sd |
| Trend | +6.5 | +3.5 |
| Trend and last gap | +5.4 | +2.8 |
| Trend, last and first gap | +3.4 | +3.2 |
| Trend, last and first gap, ends against middle | +1.9 (p = .010) | +2.0 (p = .018) |

Once the outline is held, real calls do no better than heaps. With trend and last gap alone they still do, +5.4 against +2.8, so a few common rhythms may exist. We cannot tell them from a finer outline. The densest rhythms of one sea also do not catch the calls of another clearly more often than turned ones do.

**The outline does not hang on one group.** With one Pacific clan standing for its ocean, six of seven pass (Palindrome does not, −0.4 sd). With EC1 or EC2 alone for the Caribbean both pass. Each pair of seas passes. By number of clicks 5 is weakest (p = .08), the others have p at most .01.

## The outline

Share of calls whose last gap is the longest, groups and days counted equally.

| Clicks | Chance | Pacific | Mediterranean | Caribbean |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 25% | 66% | 77% | 39% |
| 6 | 20% | 69% | 92% | 38% |
| 7 | 17% | 64% | 73% | 54% |
| 8 | 14% | 69% | 81% | 58% |

By group, against chance: Pacific clans 2.2 to 4.8 times, Mediterranean dialects 3.9 and 4.6, EC1 2.1, EC2 1.9. Among the 21 other Caribbean units, many with few days, 13 are above chance and 8 below. So it is a strong habit and no law. The average Caribbean call hardly slows down before its last gap or two. The famous `1+1+3` even speeds up.

**This was partly known.** [Weilgart and Whitehead 1993](http://whitelab.biology.dal.ca/hw/Weilgart_Coda_communication_1993.pdf) saw longer last gaps than expected in some call types and thought they may tell listeners that the call is about to end. This repository uses a long gap to forecast an ending ([a slowdown near the end](../../discoveries/closing.md)). New here is the count across three oceans, by clan, with a chance level.

## What could make it

- **A sign for the listener.** A long last gap says "I am done". Then it should steer the moment at which others answer.
- **The body.** Clicks are made with air that moves inside the head. A series may slow as air runs short, whoever listens.
- **An old inheritance.** Males travel between oceans. A habit older than the clans would look the same.
- **Recording.** A lost click makes one gap long, but at any place and not at the end. Those calls were left out in the second row above. A stray click of another whale could be added at either end. The first gap is not long, so that is not the main cause.

## What to test next

1. Frozen for a sea that is not used here: in every clan or group with 5 dates or more, the last gap of calls of 5 to 8 clicks is the longest at least 1.5 times as often as chance.
2. Body or listener: do other click series of the same whales, made with no one to answer, also end with a longer gap? If yes, it is the body.

## Limits

- Three seas are three. The p values say that the match is no accident of these recordings. They do not say how many oceans would agree.
- Clans of one sea are not independent, and Mediterranean calls are few (533 to 114 by length).
- Catalogues were marked by people who may stop at the first long pause. If a call *ends* where a long gap begins, a shorter long gap may be counted as its last.
- All tables served other questions here, and we knew common types by name.

## Credit

Hersh and colleagues, [S02](../../SOURCES.md#s02-pacific-codas) and [S782M](../../SOURCES.md#s782m-mediterranean-dialects), Vachon and colleagues, [S28V](../../SOURCES.md#s28v-caribbean-repertoires). An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
