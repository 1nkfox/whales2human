# Does A's second click predict B's second click when their starts interleave?

@vezmenov with OpenAI Codex · [T02](../theories/current/paired-opening.md).
After [#435](https://github.com/DenisSergeevitch/whales2human/pull/435)
and [#439](https://github.com/DenisSergeevitch/whales2human/pull/439).
At B's first click, a lone mark from A did not reliably predict a
slower opening. But A's second click often arrived **before** B's
second. Can the newly measured interval improve a prediction while
B is still waiting? In [#62](https://github.com/DenisSergeevitch/whales2human/pull/62)
A had time to show a short opening **before B began**. The question
here starts with the opposite order. Exploratory. The earlier tests
used all these recordings. I know their general opening patterns
and counts of second clicks by B2 in #439. No scores on this
interleaved risk set yet. No biological confirmation possible.

## Before scoring

On B's tag require one A click in [B1−.5 s, B1), A's first,
as in #439. A is a marked nonwearer, B the wearer. Require A1
at least 25 ms before B1 and A2 at least 25 ms after B1, by
B1+.5 s. Issue at A2+20 ms if B2 is still outstanding. Do not
require any subsequent A mark. One prediction per B start.
Use previously marked B openings in the last 30 s on the same
record for baseline. Use marks retrospectively attributed to
codas and callers. Exclude prior ties, unknown histories and
cross-tag disputes as in #439. No claim that these roles would
be available in real time. Audit competing clicks and echoes.

The forecast is of the first **interval** B1 to B2, in ms.
All alternatives get the lower bound e = issue minus B1.
Hold is the median of the last up to three B openings, floored
at e. Matching A's interval would place B2 just as far after
A2 as B1 was after A1. Predict halfway from Hold to A's opening
interval. Expect positive copying. Also compare full copy,
the opposite half step (floored), Last and a conditional history
using the median of **all** earlier gaps still possible at e,
falling back to Hold. For a common pace rival include the most
recent older A opening where available in this survival pool.
A shared tempo, censorship by e and echo assignment can produce
matching intervals without any response.

Use [S19A](../SOURCES.md#s19a-retagged-deployment) with the
alphabetical tag per day and exact REC, first seven development
dates, separately the other S19A dates, then [S04](../SOURCES.md#s04-may-recordings)
May sheets as in #439. Dates never split. Mean absolute error
per case, report per date and dropping each date. Require at least
20 forecasts on three dates for each S19A panel and ten on both
dates combined with both contributing in May. With support retire
the step for any panel if it loses to Hold. Candidate only if it
saves 2 ms or more in each, beats every rival including full copy,
survives date omissions and beats a selection control in each.
Other results inconclusive. Keep original results even if sparse.

## Attempts to break the prediction

Hold each actual B sequence and its history fixed. Within the
same recording rotate **A leads** (B1 minus A1) across scored rows,
keeping A2's elapsed time after B1 fixed. A synthetic interval is
the reassigned lead plus that elapsed time. All rotated intervals
still fit the interleaving and minimum lead. This preserves the
survival constraint and approximate local pace, breaks the particular
pairing, and cannot control all shared state. Include unshifted
singletons. Upper tail on saving over Hold, 999 draws including
zero offsets, add one, seed 439, require ≤.05. Report the rows
that can vary. Repeat with the median lead of the other cases
in the recording as a diagnostic only. Check separation using
raw audio in May. Verify the cases and errors independently.

As a larger selection check, mask roles on [S62R](../SOURCES.md#s62r-remote-codas)
and [S05](../SOURCES.md#s05-birth-encounter), separately CETI22,
CETI23 and the one birth encounter. A and B here mean sequences,
not animals. No SegmentWhale. Use all prior openings except
the current A pair for pace. Do not promote results on these data.
Keep recordings whole, no model fitting. Document decisions on
boundaries before running. Report even complete failure.
