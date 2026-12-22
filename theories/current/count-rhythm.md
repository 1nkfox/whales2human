# T-NEWPR · Do codas of five and six clicks share a rhythm?

**Yes, in this table, beyond what the clan explains. Exploratory: every row was already read by many earlier pages.** When the five-click codas of an encounter end on a longer gap than is usual for their clan, its six-click codas tend to do so too. The link is +.62 (95% +.40 to +.77) over 62 Pacific encounters, p .0001. So click count and rhythm are not independent choices.

This is about how codas are built. It does not show that a rhythm means anything or that a whale responds to it.

2026-12-22 · @yesetsissenov, prepared with Claude Code (Claude Opus 5.6) · [Plan](../../experiments/count-rhythm-plan.md), committed as 3aa9dcc5f before the score but not public by then · [output](../../experiments/count-rhythm-results.txt) · [later checks](../../experiments/count-rhythm-stress.txt) · [replay](../../experiments/README.md#count-rhythm)

## What was compared

Hersh et al., [S02](../../SOURCES.md#s02-pacific-codas): 22,068 codas of seven clans after exact copies are dropped. An encounter joins dates of one clan up to 2 days apart. It counts with 10 or more fives and 10 or more sixes: 6,022 fives and 2,618 sixes in six clans.

For each coda we take the log of its last gap over the mean of its earlier gaps. This does not depend on tempo and uses no type label. We average it over the fives and over the sixes of an encounter, take off clan means and correlate. Chance comes from shuffling encounters inside clans.

## The planned tests

| Test | Encounters | Link | p |
| --- | ---: | ---: | ---: |
| Main | 62 | +.616 | .0001 |
| Without any one encounter | 61 | at least +.567 | at most .0008 |
| Without any one clan | 43 to 59 | at least +.575 | at most .0040 |
| Shuffled inside clan and place | 41 | +.656 | **.042** |
| Dates up to 30 days apart joined | 45 | +.480 | .005 |
| Tempo of both counts taken off | 62 | +.616 | .0001 |
| Against worlds with no link and 5% wrong click counts | 62 | false link +.04 to +.09 | at most .0004 |

All pass, so the reading fixed in the plan is "shared rhythm beyond clan". Even 20% wrong counts give a false link of at most +.29 on average (p .011). The link by clan: SI +.92 (three encounters), PO +.85, RI +.70, FP +.66, SH +.60 and **REG +.20**. The Regular clan spaces its clicks evenly nearly everywhere, so it has little to share.

## Checks added after the score

- **A mix of clans?** An FP and an SH encounter of 2014 have evenly spaced fives, as the Regular clan does. A mixed or mislabelled encounter would shift fives and sixes together. If only codas with a last gap over 1.25 times the others are kept, evenly spaced codas cannot make the link. It stays: +.755, p .0001, 32 encounters.
- **A few odd encounters?** Without the 3 encounters farthest from their clan +.517 (p .002), without 6 +.389 (p .021), without 10 +.340 (p .091). Removing the extremes always weakens a correlation, but much of the evidence is in them.
- **Place.** Inside clan and place the link is as large but fragile: leaving out one encounter lifts p above .05 in 7 of 41 cases.
- A second program, standard library only, gives the same +.616. Ranks give +.456 (p .004), medians +.488 (p .006), the share of codas with a slow ending +.419 (p .005).
- Other pairs of counts, not independent of the main one: 4 and 5 +.50, 5 and 7 +.64, 7 and 8 +.83, 6 and 7 +.38 (p .061).

## What is already published

[Hersh et al. 2022](https://doi.org/10.1073/pnas.2201692119) report "rhythmic 'motifs' in their identity codas" for most clans. The Regular clan's nine identity codas are all evenly spaced. So a shared rhythm **between clans** is known. New here, as far as our search of abstracts and open texts shows, is the same link **between encounters of one clan**, tested on raw gaps. Rendell and Whitehead 2003 and Weilgart and Whitehead 1997 were not read in full.

## Limits

- S02 names no whales. One whale may give most codas of an encounter, so this can be a whale's style, a group's, or that of a place and season.
- Clan labels come from whole repertoires. The checks limit the effect of wrong labels and cannot exclude it.
- The rate of wrong click counts was measured off Dominica, not in the Pacific.
- One catalogue and one ocean. New encounters are needed to confirm it.

**What it changes.** A test that treats click count and rhythm as separate signals should hold the encounter fixed, or it will find this link.

**Next decisive test.** Named whales with both counts on several dates: is the link inside one whale, or between whales of a group?
