# Where two sperm whale clans meet, we cannot show that they avoid each other's identity codas

**Unresolved: the best-known sign that identity codas are symbolic markers is not confirmed at the places where clans meet, and not ruled out.**
Hersh and colleagues (2022) report that Pacific clans sharing more space use each other's identity codas less, and other codas no differently.

- **Their numbers come back exactly** from their own table: *r* = −.50, one-sided *p* = .041. Two-sided it is .072.
- **Within clans, at the places themselves:** a neighbour's identity codas make up 1.4% of codas near that neighbour and 2.0% far from it. The direction fits the claim, *p* = .22.
  In 15 of 24 clan pairs they are *more* common nearby.
- **"Identity codas yes, other codas no" is not shown.** The difference between the two links has one-sided *p* = .09.
- **Our place test is weak.** It finds a drop of three quarters every time, a halving in about half of the worlds.

[#1334](https://github.com/DenisSergeevitch/whales2human/pull/1334) · @solucas1, prepared with Claude Code (Claude Opus 5.6) · exploratory, public data ·
[plan, committed before the real scores](../../experiments/identity-near-plan.md) · [scorer](../../experiments/identity_near.py) ·
[second program and later checks](../../experiments/identity_near_check.py) · [how to repeat](../../experiments/README.md#identity-near)

## What the paper leaves open

The authors conclude that clans "make other clans' identity codas less frequently in areas of higher spatial overlap". Their test has one value per pair of whole clans.
A clan could be distinct everywhere, for reasons that have nothing to do with who lives nearby. If whales sharpen their marks against neighbours, the same clan should do so
more at the places it shares. We found no such comparison in the paper or its supplement.

## Test A: the places themselves

For clan A and another clan B: what share of A's codas are B's identity types, at A's places within 1,000 km of B and at its other places?

| | Near | Far | |
| --- | ---: | ---: | --- |
| The neighbour's identity codas | 1.41% | 1.95% | fewer nearby, one-sided *p* = .22 |
| The clan's own identity codas | 29.7% | 25.7% | more nearby, one-sided *p* = .31 |

Dealing the neighbourhoods out at random gives differences from −1.0 to +1.6 points. We saw −0.5.

*Checked after the score.* With 500, 1,500 or 2,000 km, the same recording place, single years, larger repertoires, or without the males off southern New Zealand, *p* stays between .15 and .48. Leaving out one clan
gives .06 (without RI) to .59 (without FP). The gap comes from a few places far from the neighbour with one or two repertoires each: RI in the Sea of Cortez (SOC) with 34% PALI codas (one repertoire, 201 codas), SH off southern Chile with 33% REG codas, RI at Nauru with 23% FP codas.

## Test B: is the link special to identity codas?

| Overlap of a pair | Identity, *r* | one-sided, two-sided | Other codas, *r* | Difference, one-sided |
| --- | ---: | ---: | ---: | ---: |
| Mean of both directions, as published | −.50 | .041, .072 | −.08 | **.09** |
| Smaller of the two | −.36 | .075, .157 | −.13 | .24 |
| Larger of the two | −.51 | .043, .054 | +.06 | .04 |

One test below .05 and another above it do not make a difference. The authors planned a one-sided test and report themselves that the smaller overlap is not significant.
Leaving out any one clan keeps the identity link negative (−.38 to −.70), so no single clan makes it.

## Limits

- **Unresolved is not refuted.** Seven clans and 47 clan-and-place combinations leave room for real avoidance that we would miss.
- Clans were defined from the same codas, so a repertoire full of B's identity codas would have been called B.
- PO and SI have too few places away from others and enter only as neighbours.
- A few B whales recorded near B and credited to A would hide avoidance.
- The CSV has final coda labels, the authors summed type probabilities. With labels their link is −.45, one-sided *p* = .056.
- Two programs by the same agent agree on every result they share. That is not an outside review.

**What would settle it:** recordings of one clan with and without a neighbour, in the same years, or the playback the authors propose.

Data: Hersh et al., [S02](../../SOURCES.md#s02-pacific-codas). No rows or tables are included.
