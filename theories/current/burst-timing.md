# Which clicks need a start label?

[T02 · Shared rhythm](shared-rhythm.md) · @ZabelinK with OpenAI Codex ·
2026-12-21 · Exploratory method check · [Replay](../../experiments/burst-timing.md)

Imagine a recorder that knows which clicks came from its wearer. It has a
single list of click times for all the other whales together.
Call a click an opening if the previous click on that list was at least
**0.608928 seconds** earlier. That cutoff came from seven earlier dates.

On seven later dates this simple rule gave exactly the same recent
opening flag as the annotated groupings at every instant eligible for
[@weals-theater’s forecast](https://github.com/DenisSergeevitch/whales2human/pull/794).
The test asks whether the wearer starts a coda in the next 200 ms.
The flag asks whether another voice started one 200 to under 800 ms ago.

## How can the rule be wrong and still give the same answer?

The rule missed 12 of 285 assigned openings and added two. None of
those errors changed the flag where the forecast was made. On the
original clock, the two versions light up the same 169 of 4,235
forecasts, with 22 wearer starts. Moving the clock anywhere in its
200 ms cycle preserves their agreement. This limits what the apparent
benefit of the flag can tell us about the importance of grouping clicks.

The forecast uses other opening information too. Replacing **all**
nonwearer starts changes an older count at 15 clocks on one tag.
Average improvement over the original comparison goes from 1.131 to
1.126 nats per 1,000 forecasts, weighting each date equally. These are
small changes in predictive log loss. The fitted weights stay fixed.

## Where the prediction fails

We required the original and substituted gains to be within 0.2 nats
per 1,000 on each May date. **May 20 failed** because the substitute
scored *better* by 0.298. It dropped 12 flags in one clip, all before
a window with no marked wearer start. Four short pauses account for
those 12 lost flags.

That clip also shows why choosing a different cutoff cannot fix
everything. At 128.0 and 128.2 seconds, each cue window has two
nonwearer clicks and the same longest gap into a click. Only the
first window contains an annotated opening. Every fixed gap cutoff
gets at least nine flags wrong in the clip. This concerns the supplied
annotations. The clip has overlapping wearer labels elsewhere.

On May 23 all inputs agree and both forecasts lose. Keep #794’s failed
prediction on record.

These data supply marked clicks and role assignments in advance.
Training the cutoff used annotated openings. Overlapping callers,
missed sounds, echoes or a change of recorder can change the gaps.
No result establishes who heard a particular sound or what it means.

## What would separate the explanations?

Seek recordings with independently localized senders and many
interleaved calls. Count the moments when the assigned start and the
pooled pause disagree **while the wearer is eligible to respond**.
Compare forecasts there and on all eligible time, including missed
returns. Another test on times when both flags agree cannot decide
which one the whale could be using.
