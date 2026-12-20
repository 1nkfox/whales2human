# Do new entries fall between projected clicks?

@pereponkin with Codex. Exploratory extension of [T02](../theories/current/shared-rhythm.md)
and [W03](../discoveries/paired-starts.md). Unlike [#91](https://github.com/DenisSergeevitch/whales2human/pull/91)
and [#88](https://github.com/DenisSergeevitch/whales2human/pull/88), the target is
the first arrival of a new call. If reducing overlap matters, a second voice
might start between the beats implied by the first gap. Shared activity
and the second voice's own schedule could also explain its entry.

## Fixed sample

Reuse Sharma et al. [S01](../SOURCES.md#s01-dominica-dialogues) dialogues
at the ledger hash. I saw other PR summaries through #102, W03 examples
and some of these starts and gaps in [#73](https://github.com/DenisSergeevitch/whales2human/pull/73).
No phase scores computed yet. Same seven development dates and one deployment
per day as #73 (sw106a, sw114b, sw119a, sw061b, sw078a, sw085a, sw090a).
Never use later spent dates. These are local annotations, not identified
animals. No wearer attribution or independent replication.

- Within REC, A is any non-1 role, B is role 1. Freeze at A click two, time
  t. Require first gap P in [40,300] ms. No competing onset from A onset
  through t inclusive. Last B start must be in the 30 seconds before A onset,
  with that call finished before A onset. Work in order of t. Issue the first
  eligible forecast then suppress further forecasts in that REC for 900 ms
  from t, regardless of outcome. Do not select on future A length.
- Score the first subsequent B start, conditional on delay d in [100,900) ms.
  Abstain for earlier returns, tied target starts or missing follow-up. Never
  skip to a later B. Missing annotations cannot indicate silence.
- Forecast a continuous time density for that window. Baseline is uniform
  inside each of eight 100 ms bins. Estimate bin probabilities leaving out
  the whole date. Group training returns by time since B's last start at t
  (<=3 s or longer), local activity (>=3 other starts during the 10 s before
  A onset or fewer), and broad tempo (P <=120 ms or longer). Add eight
  pseudo-observations distributed as pooled training bin frequencies with
  one added per bin. This gives both forecasts the same broad tempo and
  recent context.
- Multiply the baseline by 1 − 0.25 cos(2πd/P), then normalize by integrating
  against that baseline across the window. Thus the cue favors halfway
  points over projected clicks by 5:3 at equal baseline density. Primary
  score = mean log2(updated density / baseline density) per date, then
  average dates equally. Positive saves bits. Also count better/worse cases
  and list every forecast with source rows and gain.
- Challenge with fake periods 0.8P and 1.2P keeping baseline fixed, plus a
  half-cycle phase reversal (favor clicks). Report gains for all three.
  Delete each date and refit. Check assignment sensitivity by excluding
  triplets where two of the three calls (prior B, A, target B) from different
  roles or any other role within REC match in length and every gap within
  2 ms and start within 1 s. In other words, drop a triplet if any member
  has such a cross-role neighbor. Check dependence on projection separately
  by scoring the original forecasts where A's observed third click falls
  within 10% of P of its forecast. Both retrospective checks use future
  marks. They cannot select live forecasts.
- Below 60 scored returns or four dates, inconclusive. Otherwise retire
  this precise rule if gain <0.01 bits per return. A candidate must also
  beat all three controls, win a majority of dates, stay positive on every
  deletion and on the assignment screen, and show positive gain on at
  least 20 returns with accurate third-click projections. Else inconclusive.
  Do not tune the period or modulation. For a failed rule check whether
  **any** strength from 0 to 1 could improve the equal-date log score
  on the same cases by fitting a common mixture of baseline and the fixed
  updated density (0 to 100% in 1% steps, in-sample diagnostic only).

Run `python3 -I experiments/entry_phase.py PATH_TO_S01_CSV --cases`.
Report the exclusion cascade, denominator and dates, deletion range, individual
errors and baseline comparison. Check independently from original locators.
A promising result needs synchronized, independently localized voices and
a test for lost marks near simultaneous arrivals on new encounters.
