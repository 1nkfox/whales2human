# Does an intervening train predict a longer next gap?

[T02](../theories/current/shared-rhythm.md) · @vezmenov · 2026-12-21

At the second click B2 of an apparent train, if a different train
has clicked between B1 and B2, predict that B will wait a little
longer. This tests a pause, distinct from moving toward the other
tempo in [#456](https://github.com/DenisSergeevitch/whales2human/pull/456)
or avoiding projected collisions in [#451](https://github.com/DenisSergeevitch/whales2human/pull/451).
The strongest alternative is that peak matching joins unrelated
clicks, echoes or interference. An ordinary change in B's tempo
could also look like a response.

## Before waveform inspection

Nine pairs from the Watkins Marine Mammal Sound Database (WHOI and
New Bedford Whaling Museum), [wmmsdb](https://archive.org/details/wmmsdb),
[S63W in #63](https://github.com/DenisSergeevitch/whales2human/pull/63)
by @vsem-azamat. Academic use, no reposting. Read catalog, lengths,
rates and channel counts only for these 18 files. Pair adjacent
files on the same tape with BA2A in GS and channel codes 42B/C,
321/322 or 32B/C. Omit unpaired 83019001. Five pairs on 9 Nov
1983 and three on 20 Mar 1984 last just 0.71 s each. Try these
first. Keep 28 Apr 1987 (35.625 s) apart. No pooling with other
cuts on the same date as independent observations. The 1984 date
also appears in #456. Other archive analyses may use these calls.

Also run a separate exploratory check on all 38 common-rate groups
from #456 (already studied). Use channels 1 and 2, then ask if both
trains and target find support on **both remaining microphones**
without choosing any forecast with those two channels. Keep
27 April 1995 separate because of the interference concern in #456.

## Timing, score and failure

- Detect impulsive peaks separately, link them by waveform within
  ±25 ms. Require two B clicks 80–450 ms apart with lag agreeing
  to 1 ms. Require two similarly coherent A clicks, A2 strictly
  inside B1–B2, at least 20 ms from each boundary. No reused
  peaks. Require a lag contrast of at least 5 ms, stable order
  across microphones and unique histories. No clustering by the
  interval to be predicted. The channels may be misaligned.
  Paths are candidates only. Neither roles nor hearing verified.
- Issue 40 ms after B2 on channel 1. Predict 1.1 times B1–B2
  versus repeating B1–B2, using only the prefix. Target the
  first subsequent linked peak on B's path within 450 ms. Abstain
  on targets possibly underway by issue. Missing or truncated
  continuations remain unknown. Report them. Measure absolute
  error in ms on identical targets. Compare to the same extension
  on histories with no qualifying intervening train. Shift only
  channel 2 by ±120 ms as a false alignment check.
- Within each date average over eligible targets, then weight dates
  equally. Give each date, delete one date, sign flips over dates,
  individual misses and a separate recount. For the new cuts require
  at least three targets each on two dates including 1987, a 5 ms
  gain, positive on both sides of the split and after every deletion,
  better than the no-train change and more targets than either
  false alignment. Missing support or no usable controls means
  inconclusive. The separate four-channel test needs three supported
  dates outside 1995 and the same gain and robustness checks on
  confirmed paths. A failure there cannot settle the short cuts.
  Freeze detector details before scoring.
