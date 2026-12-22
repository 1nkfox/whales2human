# T-1577 · A coda forecasts that a whale stays at the surface a little longer. A companion's dive forecasts little

**A coda in the last minute forecast that a whale would stay.** On six Dominica dates a forecast that already knew the whale's own movement and its companion's got better when told of codas (+.21 bits per departure, p = .023, planned limit .025), on all six dates. None of 60 departures followed a listed coda within the minute, where about 8 were expected.
**This is not yet a listener.** The codas include the whale's own. For another whale's codas alone, while the whale itself was silent, it is not shown (p = .06 to .09). Whales in a calling bout at the surface may simply not be about to dive, whoever calls.
**Not repeated so far.** Nine other tags showed nothing, but held too few codas to tell ([#1593](https://github.com/DenisSergeevitch/whales2human/pull/1593)).
**The companion's movement did not carry over** from the Gulf of California to Dominica (+.020 bits, p = .09).

@Danikanik · [#1577](https://github.com/DenisSergeevitch/whales2human/pull/1577). Question, plan and scoring by Claude (Opus 5.6) through Claude Code · [plan and frozen model, public before the score](../../experiments/next-move/plan.md)
· [output](../../experiments/next-move/output.txt) · [replay](../../experiments/README.md#next-move)

## Why we asked

The project asks what one whale tells us about another's next move, beyond that whale's own earlier movement. Our earlier pages counted coincidences. A forecast is stricter. Every ten seconds it may use only what is known by then, and it is scored on whales it was not fitted to.

## How it works

1. **The whale's own forecast.** When will it leave the surface for a dive below 200 m, and when will it turn up from the bottom? From the time in the present state, its earlier dives and rests, its depth and speed. Fitted on ten whales of the [Gulf of California](https://doi.org/10.5441/001/1.rj857167) (Irvine et al. 2019, CC0).
2. **The companion's movement.** On four close whales there, one cue out of many tried helped: the companion went under within the last two minutes, chance to leave x1.64. For turning up nothing helped. This was frozen.
3. **Dominica.** Pressure of 13 tags on six dates (S06, Jacobs et al.), untouched by the fitting. Then codas from S19A, their weight learned on five dates and scored on the sixth.

| Forecast on whales not fitted to | Gain, bits per event | By chance | p | Planned rule |
| --- | ---: | ---: | ---: | --- |
| Leave, companion's movement, Dominica | +.020 | −.009 | .09 | not transferred |
| **Leave, a coda in the last minute** | **+.211** | .000 | **.023** | **sound adds** (≤ .025) |
| Turn up, a coda in the last minute | +.016 | −.010 | .09 | not shown |
| Leave, movement, whales kilometres apart | +.001 | −.004 | .29 | no decision |
| Leave, movement, over 20 km apart | −.008 | −.009 | .48 | no decision |

In plain words: at a random moment of a rest a whale left within two minutes 16% of the time. If a coda had been listed in the last minute, never in 525 moments. After a companion's dive it was 19% against 14%.

## Trying to break the coda result

All chosen after the score.

- **Any one date left out:** p ≤ .01, with codas moved round inside each rest. That comparison keeps long rests full of codas, and gives p = .002 for all dates.
- **A deaf tag?** A tag at the surface lists few calls ([T-1487](https://github.com/DenisSergeevitch/whales2human/pull/1487)). Where the companion's tag was under water for the last minute, codas on it still came before none of 31 departures, 3.8 expected (p = .024).
- **The whale's own posture.** A whale that spent the last minute below 2 m never left from there, and codas are often listed just then. Told of the last five minutes of its own depth, the forecast still gains from codas: +.158 bits, p = .034 on slid codas, five of six dates.
- **Whose coda?** The whale's own: x0.22, p = .03. Another whale's: x0.19, p = .044. The tagged companion's own: x0.45, p = .07. **Another whale's while the whale itself had been silent for five minutes: x0.41, p = .06 to .09.** None of 64 departures, but only 4 to 6% of the moments, so about three would be expected.
- **A calling bout?** Told that codas were heard earlier in the same rest, the last minute adds +.074 bits (p = .07). So much of the effect may be the bout and not the single coda.
- **Without any model,** by a second program: of 24 rests with codas, 1 had one in the last 60 s (4.8 expected, p = .024), 1 in the last two minutes (7.0, p = .003). The five-minute row of that program is **not evidence**, see the next point.
- **False alarms.** We drew departures anew from the whale's own forecast, with the codas left where they are. If codas did not matter, the planned comparison would pass in 8% of such seas, the one inside the rest in 4 to 7%, the second program in 0 to 3% at one and two minutes. **At five minutes the second program passes in 25%,** because codas come early in a rest for whatever reason. We do not use that row. A true x0.16 would be found in 69% by the planned comparison.
- **The one exception** is a coda 2 seconds before a whale left. The forecast is made every ten seconds and had not yet heard it, so "never" holds for the forecast and not for the sea.

## The companion's movement

It is weak everywhere. Without 2 March 2015 nothing is left (−.007). A cue of one minute gives p = .03, of five minutes p = .18, and from hour 3 of a pair −.017 (p = .73).
That fits what we knew. Companions often leave **within ten seconds** of each other ([T-1384](https://github.com/DenisSergeevitch/whales2human/pull/1384)), and nobody can forecast the second from the first in that time. **A miss here is weak:** a cue of x4 would be found in only 55% of tries.

## Limits

- Six reused dates, 60 departures. The planned p-value is just inside its limit, and it is one of three planned tests on Dominica.
- Silence before a dive was already seen in part: before joint departures ([T-1405](https://github.com/DenisSergeevitch/whales2human/pull/1405)), and not beyond luck on seven other tags ([T-1442](hush-then-call.md)), where departures were only estimated from clicks. New are the forecast, the whale's own movement as a rival, and measured departures.
- Codas of both tags of a date are pooled, and one coda can be listed twice.
- Nothing here shows that a coda keeps a whale at the surface.

## What would settle it

**Ten other tags were tried and could not tell** ([#1593](https://github.com/DenisSergeevitch/whales2human/pull/1593)). The frozen forecast did not gain from codas there (p = .196), but a coda fell in only 6 of 48 rests, with 0.2 departures expected after one. So this result is still unrepeated.
Needed are recordings with depth and many codas at the surface, among them many of another whale while the wearer is silent. That last part decides whether a listener is involved.
