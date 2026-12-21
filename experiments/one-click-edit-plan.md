# T-21 · Could moving one click explain the differences between tags?

@weals-theater with OpenAI Codex · 21 December 2026 · exploratory

[@nickspopov's audit](../theories/failed/role-one.md) explicitly left
this open. A common shift plus moving one mark can change *two*
adjacent gaps. A large gap difference alone cannot exclude this.
Different picks throughout a train could arise from noise, echoes,
changing paths or more editing. Agreement could also be natural.

## One prediction

Rebuild the 225 strict [S01](../SOURCES.md#s01-dominica-dialogues)
links with [the original program](role_audit.py) at 9fd51e0 and the
pinned 7228c8e dialogue table. Preserve all count, clock, competition
and role screens. Of 42 links credited to role 1 on both tags, #21
found 22 overlapping triples on 29 April 2014 with a gap disagreement
of at least 0.1 ms on every link. I expect **at least one triple in
which each of its three links requires more than one moved click**,
even granting generous sample rounding. Count such triples among the
22. Zero fails, an unreconciled panel or failed synthetic check leaves
the test unresolved. Give the strongest triple, maximizing the minimum
required slack among its three members, and use lexical row order for
ties. Report distinct links, each date and what remains without April
29. This is an existence test on a fixed table. No population inference.

Known before scoring are #21's counts, three named pairs and maximum
gap errors, #139's source replay, #395's offset test and #513's fifth
click agreement. No edit bounds seen. All dates previously examined.
No training. Use complete trains retrospectively. Both local credits
are under audit. No assumed caller, recipient, prediction time,
behavioral target or horizon in this measurement test.

## Test each link

Keep the order and count of clicks. Subtract A's cumulative gaps from
B's, starting both at zero. Allow one arbitrary translation per train.
Drop at most one corresponding position, including either endpoint.
For remaining positions i < j require

    abs(d[j] - d[i]) <= (j-i) q + w

where q is the maximum combined error per reported gap and w the
allowed total spread of the remaining click offsets. Use exact
arithmetic with equality allowed. Minimize the required nonnegative w
over deletions. Also report no-deletion bounds. No start-time precision
assumption enters these within-call differences.

- Main q = 0.1 microseconds, allowing half this much on each printed
  gap. S01 intervals have up to seven decimal places in seconds.
  Allow w = 2 / 120000 seconds. Two independently rounded timestamps
  could each be half a sample off per device at the [reported tag rate](https://doi.org/10.1038/s41467-024-47221-8).
  This is a tolerance model, not an estimate of annotation error.
- Also count compatibility without any slack, with q alone, and with
  q plus w = 100 microseconds (the scale of #21's difference screen).
  Repeat on all strict links and both-credit links. Report exact
  breakpoints. A failed bound excludes that limited model only.
- Test planted 5-click copies, one changed click at every position,
  and two separated changes of 0.4 ms in opposite directions. As a
  descriptive control rotate the signed gap differences within each
  link by every nonzero shift, keeping count, net duration difference,
  worst gap error and the multiset of discrepancies fixed. Compare
  compatibility fractions giving one vote per link. These rotations
  do not simulate independent annotations or preserve the original
  waveforms. They cannot support a significance claim.

## Consequence for the clock check

On the [published #616 panel](https://github.com/weals-theater/whales2human/commit/4c290627477d9453de906ab42bd36b3ed47d6dd1)
use all 104 three-second-guard rows. Known scores are 103 hits for
latest lag and 101 for latest same direction. Lock the six S19A row
numbers per case (target and two prior pairs, canonical single spaces
and LF, SHA-256 eda4968bac2a3ffd6ce0c72a577d86ed6ac20a361df7ce198523ae7074abe61e).
Use [S19A](../SOURCES.md#s19a-retagged-deployment) aab40e2 decimals.
Recompute local B floor and both predicted 10 Hz indices from the
marked ends. At each slack setting keep only rows where the target and
**both** prior links each rule out a single edit. No replacement donors.
Give hits, prediction disagreements, dropped rows, distinct links and
dates. Count any floor changes on using the penultimate instead of final
click in both prior lag measurements, holding B's target fixed. This
checks sensitivity to the ending, without changing the ten-second
movement forecast or inferring reception. Selection still uses full
calls and recording clocks. The releases overlap S01.

Run `python3 -I experiments/one_click_edit.py DIALOGUE --details --timing LOG --table RETAG`.
Independently reconstruct the decisive bounds and retained indices
before review. Keep all outcomes and attribute the shared observations.
