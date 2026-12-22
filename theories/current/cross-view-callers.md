# Do the two views of one coda name the same caller?

@aklto with Claude Code · 2026-12-22 · PR number not yet assigned · branch `hear-who-cross-view` · reused recordings

**The frozen gates passed, but on one date. The progress bar does not move.**
A coda logged on two tags of one day is one call by one whale. We used
those codas to check caller rules. A pulse-interval rule chosen on
31 March 2015 never gave a held-out coda to both wearers (0 of 57
decided). Where the two views could be timed against each other, the
whale it named was the one whose tag heard the call first in 73 of 77
comparisons. That meets every frozen gate. But 50 of the 57 codas and
every timed comparison come from **one pair on 1 April 2015**. On the
development date the same rule contradicted itself on 8 of 79 codas, and
arrival order there was no better than chance. The authors' `Focal`
credits gave the call to **both** wearers on 51 of 213 decided matched
codas, and on 37 of 61 on 29 April 2014. Where only one tag credits its
wearer, that tag heard the call first in 149 of 153 held-out comparisons.

[Plan](../../experiments/hear-who-cross-view-plan.md) (commit before scoring) ·
[Matcher](../../experiments/hear_who_match.py) ·
[Scorer](../../experiments/hear_who_score.py) ·
[Post hoc checks](../../experiments/hear_who_posthoc.py) ·
[Independent recount](../../experiments/hear_who_check.py) ·
[Clock table](../../experiments/hear-who-clocks.tsv) ·
[Replay](../../experiments/README.md#cross-view-callers)

## Why this test

Every later stage needs to know who made each call. On tag pairs the
caller rule in use is the `Focal` credit of
[S19A](../../SOURCES.md#s19a-retagged-deployment) (Assayag, Gero,
Paradise and Diamant; Dominica Sperm Whale Project recordings). Earlier
work scored pulse-interval votes **against** those credits
([T-650](../failed/credit-check.md)), split a fitted clock by credit
([T-877](depth-credit.md)) or set S01 roles against arrival differences
([T-395](role-arrival.md)). Related open work: #1418 (physical
wearer-vs-other features scored against credits, inconclusive), #66 (45
double credits unresolved by reannotation), #1538 (open-set caller
verification), #1512 (overlap coverage on two tags) and #1514 (seconds of
disagreement between two tags on one Norway whale). Here the credit is one rule under test. The
ground truth is the match itself. The two views are one call, so a rule
must name one whale in both. Arrival order adds a physical check that
needs no clock zero. Within one excerpt, a call by A's wearer should give
a smaller `tA − tB` than a call by B's wearer a few seconds later.

## Matching and clocks (label-free)

Rows on two tags of one date match when click counts agree (≥3) and every
inter-click interval agrees within 2 ms. Offsets within 5 s of the
pair's mode are kept and made one-to-one. Hebrew month names in `Date`
are normalised first. The matcher reads no label or pulse interval.

| Pair | Date | Matched | Offset median (s) | Range (s) | Drift (ppm) |
| --- | --- | ---: | ---: | --- | ---: |
| 090a/b | 31 Mar 2015 | 176 | 1449.7150 | 1449.6454–1449.8057 | −5.65 (resid SD 1.49 ms) |
| 119a/b | 29 Apr 2014 | 75 | 1870.1607 | 1870.1469–1870.1732 | +4.76 (5.50 ms) |
| 091a/b | 1 Apr 2015 | 60 | 2000.2020 | 2000.1958–2000.2448 | −6.15 (1.58 ms) |
| 078a/c | 19 Mar 2015 | 9 | 2466.8383 | 2466.8277–2466.8862 | −463 (one bout, not a drift) |
| 078b/c | 19 Mar 2015 | 4 | 1242.6144 | 1242.6128–1242.6157 | one bout |
| 133a/b | 12 May 2016 | 9 | 109.2380 | 109.2366–109.3769 | −10.3 (2 excerpts) |
| 100a/b | 10 Apr 2015 | 1 | 10047.3368 | — | — |

The sign is `t(first tag) − t(second tag)`. Earlier pages quote
−1449.7 s for 090a→090b. The two conventions are the same. The
[clock table](../../experiments/hear-who-clocks.tsv) gives every excerpt
pair (n, first time, median, range, SD) and each pair's OLS drift and
residual SD. Within one excerpt the offsets span about 0.1–2 ms. Across a
day they drift by up to 160 ms (090a/b). A single constant offset per
pair is therefore wrong by up to ±80 ms.

## Results

| Rule | Set | Decided | Contradictions | Rate (Wilson 95 %) | Arrival concordant / discordant |
| --- | --- | ---: | ---: | --- | --- |
| R1 `Focal` | dev 090a/b | 86 | 8 | .093 (.048–.173) | 4 / 3 |
| R1 `Focal` | held-out | 127 | 43 | .339 (.262–.425) | 149 / 4 |
| R1 · 119a/b | held-out | 61 | 37 | .607 (.481–.719) | 28 / 1 |
| R1 · 091a/b | held-out | 58 | 6 | .103 (.048–.208) | 121 / 3 |
| R2 IPI, δ = 0.025 ms | dev 090a/b | 79 | 8 | .101 (.052–.187) | 15 / 8 |
| **R2 IPI, δ = 0.025 ms** | **held-out** | **57** | **0** | **0 (0–.063)** | **73 / 4** |
| R2-own | held-out | 51 | 0 | 0 (0–.070) | — |

R1 is a recount. Earlier PRs had published the double-credit counts
before the plan. δ was chosen on 090a/b. No grid value reached 5 % there
(best .101 at 0.025 ms), so the plan's fallback took the smallest δ.
**Frozen verdict: PASS** (57 decided on 2 dates, 0 contradictions, Wilson
upper .063, arrival .948 over 4 excerpts). The
[recount](../../experiments/hear_who_check.py), written separately with
the standard library only, gives the same matches, counts and verdict.

## Why the bar stays at 3 of 4 (post hoc checks)

- **One date carries it.** 091a/b gives 50 of the 57 decided codas and
  all 77 timed comparisons. The second date, 078a/c, adds 7 codas and no
  timed comparison. Without 1 April 2015, R2 decides 7 codas on 1 date,
  below the gate. This 1 April date is listed as
  [spent](../../experiments/README.md#which-recordings-count), and other
  pages flag its early timing. [T-395](role-arrival.md) found the same
  pattern with S01 `Whale` roles. Roles tracked arrival difference
  (p = .0002), but without 1 April 2015, p = .287. Our arrival check
  shows nothing new beyond that date.
- **The hardest pair cannot be scored.** 119b has only one unmatched
  `Focal` coda with a pulse interval, so it has no signature. R2 decides
  nothing on 119a/b. That is the pair where `Focal` credits both wearers
  on 37 of 61 codas.
- **The rule depends on the signature gap.** The gaps between wearer
  signatures are 0.19 ms on 091a/b, 0.36 ms on 078a/c and 0.11 ms on
  090a/b. The rule works where the gap is wide and fails on the
  development pair, where it is narrow. With wider δ on the held-out
  pairs, contradictions rise to 1, 2 and 5 at 0.05, 0.075 and
  0.10 ms, out of 68 or 69 decided.
- **Arrival evidence is real but small.** Shuffling R2's calls among
  decided codas within each excerpt gives a one-sided p of .0005 on the
  held-out pairs (2,000 shuffles) and .21 on 090a/b. In three of the four
  091 excerpts the median offset gap is only +0.35 to +0.55 ms. Drift
  inside a 30 s window is at most about 0.2 ms, and the calls interleave
  in time. The fourth excerpt has +4.3 ms. On 090a/b the gaps are −1.15
  to +0.15 ms. Either the wearers were too close to separate, or the
  calls are wrong. Nothing here can tell which.
- **Not independent of the credits.** Signatures come from each tag's
  unmatched `Focal` codas. R2 agrees with single `Focal` credits on 48 of
  49 held-out codas. The two views' pulse intervals differ by a median of
  only 0.033 ms, which may mean shared processing. It resolves 5 of the
  43 held-out double credits, all to 091b's wearer.

## What this shows and what it cannot

- On tag pairs, a `Focal` credit on one tag only is consistent with
  arrival order on the excerpts that can test it (149 / 153). A credit on
  both tags is always wrong for one of them. Such double credits make up
  9 % of decided matched codas on 090a/b, 10 % on 091a/b and 61 % on
  119a/b. Any listener design that takes `Focal` as the caller should
  drop matched codas credited on both tags, or resolve them with an
  independent cue.
- A narrow pulse-interval rule (δ = 0.025 ms) is self-consistent on the
  pairs whose wearers differ by at least 0.19 ms. This rests on one date.
- Nothing here checks untagged callers. "Nobody" answers are not tested.
- All dates are reused, so this is not biological replication.

## Next decisive test

Score the frozen rule unchanged (δ = 0.025 ms, signatures from unmatched
`Focal` codas) on a tag pair from a date not in S19A that has
synchronized clocks and at least 30 shared codas, with wearer signatures
at least 0.15 ms apart. Pass needs the same gates on at least two such
dates.
