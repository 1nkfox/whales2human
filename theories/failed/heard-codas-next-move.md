# T-1816 · Does hearing a coda help to forecast what a whale does next?

**Not shown.** Codas of other whales heard in the last 5 seconds did not improve a forecast of a tagged whale's next 10 and 60 seconds made from its own past. Of 1,000 streams of codas, the real one and 999 moved by 1 to 10 minutes, 618 score at least as high as the real one (p = .618, limit .05). **This does not refute a reaction.** A shared, prompt, full reaction to 1 coda in 3 would have been found in nearly every try, one to 1 in 5 in more than eight of ten. Nothing is said about rarer, weaker or personal reactions, or about any reaction that depends on depth.

2026-12-23 · planned test, run once · @yesetsissenov with Claude (Opus 5.6, Claude Code) · [#1816](https://github.com/DenisSergeevitch/whales2human/pull/1816) · [Plan](../../experiments/listener-plan/plan.md), public in [01040da](https://github.com/yesetsissenov/whales2human/blob/01040dacd5abd343a8c0baf0f147d841617c1fd9/experiments/listener-plan/plan.md) before the run · [Scorer](../../experiments/listener-plan/listener.py) · [Output](../../experiments/listener-plan/result.json) · [Replay](../../experiments/README.md#listener-plan)

## Result

13 dates off Dominica, one tag each, 1,923 forecast moments. The forecast knows depth, rotation, activity and the whale's own codas. One score joins ten cues of the last heard coda with four outcomes: depth change over 10 and over 60 s, rotation and change of course. All 13 dates gave 999 displaced copies.

| Place of the real stream among 1,000 (1 = strongest) | All 13 dates | Without 2 March 2015 |
| --- | ---: | ---: |
| **Main score** | **618** (A) | 723 (B) |
| The same score for codas heard after the movement | 425 (K) | 332 |
| Second score, by the time since the coda | 986 | 958 |
| Second score for codas heard after the movement | 532 | 337 |

The plan reads the rows in order. A over 50 means "Not shown", and nothing further is asked. The second score decides nothing.

**Check.** A second program, written by another agent from the words of the plan, gave the same eight places and the same 16 scores to eight decimals. It used our trained forecast and did not train its own. It is not in this PR.

## What it means

- **A frequent, prompt and full reaction that all these whales share is unlikely on these dates.** With 999 copies the main score found a made-up one to 1 coda in 3 in 100 of 100 tries, and to 1 in 5 in 90 of 100. "Full" is 10 s of 0.3 m/s downward, body movement 1.5 times as wide and a turn of 20 degrees.
- **Much is left open.** With 199 copies a reaction to 1 coda in 10 was found in 49% of tries, one to 1 in 3 that goes up in some whales and down in others in 36%.
- It says nothing about what codas mean.

## Limits

- **Dates already used.** All 13 were scored for movement before. With dates up to three days apart joined, they are 10 encounters.
- **One long date.** 2 March 2015 holds 793 of the 1,923 moments (41%).
- **Missing codas.** Tables of tag codas list few calls near the surface and at great depth. The made-up tries leave out codas in the same way.
- **No table by date, cue or outcome.** The plan forbade it, so that nobody picks a cue from these dates. We did not look.
- **A displaced stream can win by chance.** Before the run we compared both programs on one displaced stream. It had places 7, 1 and 624, which would have read "a lead". The plan expects this in 1 to 3 of 100 empty tries. No option was changed after it.

**Next decisive test.** 20 to 24 new dates with at least 90 forecast moments each, for a full reaction to 1 coda in 5, with uncut sound, movement at 10 Hz and callers proven by a second tag. The [plan](../../experiments/listener-plan/plan.md#what-a-confirmation-needs) has the numbers. These 13 dates should not be asked again.
