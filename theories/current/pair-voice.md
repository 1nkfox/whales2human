# Do the opposite credits on two tags come from two voices?

[T-297](pair-range.md) follow-up · [#PR](https://github.com/DenisSergeevitch/whales2human/pull/PR) · @egbred · 2026-12-21 · exploratory, reused recordings

**Two voices, by the rule frozen in advance.** [T-297](pair-range.md) found
that codas credited to the two tagged whales reached the two tags with nearly
the same delay. It could not tell whether that meant a close, stable
arrangement of two whales or one whale credited to both. We compared the
pulse spacing inside the clicks (IPI), which depends on head size and is
measured on each tag's own recording without using arrival times. On
31 March 2015 the codas credited to PINCHY had a median IPI of
**3.425 ms**, and those credited to FORK **3.279 ms**. The difference,
**+0.146 ms**, matches the difference between the two whales' own
signatures (+0.117 ms). Only 1 of 20,000 random relabellings of the same
links gave as large a difference. On 1 April 2015 TBB and SAM separated the same
way (−0.188 ms against −0.192 ms expected), with their codas alternating
within the same two-minute bouts.

**So one source did not make the linked codas credited to both whales.**
On 31 March, the links whose voice agrees with the credit still give a
two-way path difference of **+0.11 m (se 0.34)** over 7.9 hours. By the
criterion written in T-297, the explanation of a close, stable arrangement
stands for that day. On that day 17 of 55 links credited to PINCHY lie
nearer FORK's same-day signature. Two of them are the W02 rows that
[T-71](voice-marker.md) had already flagged. The third pair, 29 April 2014, is inconclusive because TBB
had only one usable coda that day outside the links.

[Plan](../../experiments/pair-voice-plan.md) ·
[Script](../../experiments/pair_voice.py) ·
[Second implementation](../../experiments/pair_voice_check.py) ·
[Replay](../../experiments/README.md#pair-voice)

## What was compared

Each link is one coda heard on two tags on the same day. It is credited
(role 1) to the wearer of exactly one tag. The link set is exactly
T-297's: 152 directed links from [Sharma et al., S01](../../SOURCES.md#s01-dominica-dialogues).
Three tag pairs have links in both directions. Each S01 row was joined to
[Assayag et al., S19A](../../SOURCES.md#s19a-retagged-deployment) on recording, start, click count and every
interval within 0.1 ms. A view's coda IPI is the median of its valid click
IPIs (at least three). A link's IPI is the mean of its two views. Under
either reading each link has one near and one far view, so a near/far bias
cancels.

A wearer's **signature** is the median IPI of her own-tag role-1 codas that
were never matched to a coda on the other tag. **Agreement** means the link
lies nearer the credited wearer's signature than the other wearer's.

| | 090a–090b | 091a–091b | 119a–119b |
| --- | --- | --- | --- |
| Date | 31 Mar 2015 | 1 Apr 2015 | 29 Apr 2014 |
| Wearers (a, b) | PINCHY, FORK | TBB, SAM | SALLY, TBB |
| Signatures, ms (codas) | 3.458 (66), 3.342 (18) | 2.917 (23), 3.108 (17) | 3.150 (15), 2.933 (**1**) |
| Expected difference E | +0.117 | −0.192 | +0.217 |
| Links credited a / b (valid) | 57 / 13 (55 / 13) | 24 / 24 (24 / 24) | 7 / 15 (7 / 15) |
| Median link IPI, a / b | 3.425 / 3.279 | 2.898 / 3.085 | 3.117 / 2.900 |
| Observed difference Δ | **+0.146** | **−0.188** | +0.217 |
| Agreement a / b | 38/55, 13/13 | 24/24, 19/24 | 5/7, 14/15 |
| Shuffle p, one-sided | 0.0001 | 0.0002 | 0.022 |
| **Frozen verdict** | **two voices** | **two voices** | inconclusive, no contrast |

The rule needed |E| ≥ 0.10 ms, at least 10 signature codas and five links
each way. Two voices required both agreements at least 2/3, Δ at least half
of E in its direction, and p ≤ 0.01. One voice required |Δ| ≤ 0.05 ms. On
31 March the PINCHY agreement, 38 of 55, cleared the 2/3 bar by one link.
The other three conditions passed with margin. The
method check fixed in advance also passed. On 1 April timing had already
separated the two directions, and the IPI rule found two voices there too.

Single views give the same sign. On 31 March Δ is +0.175 ms on PINCHY's
tag and +0.125 ms on FORK's, and on 1 April −0.175 ms on TBB's and
−0.204 ms on SAM's. Half the gap between the two views, +0.025 and
+0.015 ms, is close to the near/far effect T-71 measured (+0.017 ms).

## Checks against the obvious objections

All checks below were chosen after the verdicts and cannot change them.

- **Slow drift in measured IPI.** On 1 April the two credits alternate within
  two bouts. Shuffling credits only within bouts never reached the observed
  −0.188 ms in 20,000 tries. On 31 March FORK's credits come from one bout
  (12 links) plus one link. All nine bouts with PINCHY credits have medians
  of 3.39–3.46 ms, against 3.28 ms for FORK's bout. In the one mixed
  bout, rows 2265–2270, FORK's coda reads 3.196 ms and PINCHY's three read
  3.367–3.429 ms. The planned time-local guard could score only five links,
  because few uncontested codas lie within 15 minutes of a link.
- **A reference that does not depend on that day's labels.** FORK also wore
  tags on 19 and 26 March 2015. Her signatures there, **3.267** and
  **3.317 ms**, match the FORK-credited links (3.279 ms). With either of them
  in place of her same-day value, 50 or 48 of 55 PINCHY credits agree.
  FORK's same-day signature, 3.342 ms from 18 codas, is the highest of her
  three. TBB's other deployments give 2.917 and 2.925 ms, matching his
  credited links on 1 April and 29 April.
- **Pulse-count errors.** Some far views read about half or double the
  interval. Dropping views more than 25% from the two signatures' mean
  removes 2, 4 and 3 views. Agreement becomes 39/55 and 13/13, 24/24 and
  23/24, and 5/7 and 14/15. In all five SAM-credited misses on 1 April the
  far view, on TBB's tag, is off: four read 1.45–1.50 ms and one 2.90 ms.
- **Copied annotations.** If the second view's click times had been copied
  from the first, equal delays would mean nothing. They were not. The
  largest interval difference between the two views has a median of 83 µs
  (31 March) and 150 µs (1 April, 29 April). No link has identical intervals.
- **Refit with verified credits.** Keeping only links that lie nearer the
  credited wearer by at least 0.02 ms, q is +0.11 m (se 0.34) on 31 March
  with 37/13 links, and +1.89 m (se 0.27) on 1 April with 24/23. A quadratic
  clock gives −0.01 m (se 0.44) and +1.60 m (se 0.25).

## The 29 April 2014 pair

TBB has 54 role-1 codas on 119b, but only one was never matched to SALLY's
tag. The frozen rule therefore abstains. Descriptively the TBB-credited links
(2.900 ms) sit 0.017 ms from TBB's signature on other deployments, and the
SALLY-credited links at 3.117 ms. Within bouts the picture is not clean. In
rows 3443–3451 the one TBB credit reads 3.279 ms and the one SALLY credit
3.008 ms, the reverse of the expected order. [T-71](voice-marker.md) already
treats the wearer labels on this day as unreliable. This audit does not
change that.

## What it means for other work

- The one-source reading of T-297 does not hold on 31 March or 1 April. On
  31 March two voices produced near-equal delays for hours. The two sound
  sources must then have stayed in an arrangement where each is about
  equally far from both tags, for example close together. T-297's closing
  score is unchanged. Its one-way bouts on 31 March still have no drift
  bound, because that day has no two-way bout.
- For paired-tag tests, the voice agrees with the role-1 credit for most
  directed links on these two days. Up to 17 of the 55 PINCHY credits on
  31 March are exceptions: 12 by at least 0.02 ms on the same-day
  signatures, and 5 to 7 with FORK's other-day signatures. The six lowest,
  S01 rows 2071, 2073, 2100, 2152, 2227 and 2266 (header = row 1), read
  3.26–3.37 ms. Flag them before using them as PINCHY's calls.
- IPI cannot name an individual. The 90 links credited to neither wearer on
  31 March, other voices, have a median of 3.296 ms, close to FORK's. A
  FORK-sized third whale could account for some of the exceptions.

## What this cannot show

- These are reused recordings. 31 March and 29 April were development dates,
  and 1 April was spent by F04. Many earlier PRs used the same links. T-71
  published two of the 31 March link IPIs and all the signatures before this
  plan was written. This is a calculation on the same data, not a
  replication.
- The IPIs are the S19A table values, not new measurements from audio.
- A link is one coda. Links in one bout are not independent. The shuffle p
  treats links as exchangeable and is optimistic on 31 March, where FORK's
  credits come from one bout.
- No listener, behaviour or forecast is tested.

## Next test

Measure IPI directly from the audio for the 17 ambiguous PINCHY credits and
FORK's bout on 31 March, blind to the credit. Then test the arrangement
reading geometrically on a deployment with three or more synchronized tags,
where positions rather than path differences can be solved.

## Independent check

[pair_voice_check.py](../../experiments/pair_voice_check.py) was written
separately. It does not import either project script. It rebuilds the links
with its own matching, joins S19A by recording, click count, start and full
interval vector, and uses its own shuffles. It reproduced every link count,
signature, median, difference, agreement count and verdict for all three
pairs. Its one-sided p values were 0.00005 (the smallest possible), 0.0001
and 0.021. This checks the calculation on the same data.
