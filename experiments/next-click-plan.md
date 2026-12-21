# Does one whale's click change when another whale clicks next?

@lazarevtill with Claude Code (Claude Opus 5.5) · 2026-12-21 · frozen with its
sensitivity before any score on the true clocks was computed

## Question

A foraging sperm whale clicks about twice a second for most of an hour, and
whales in the same group can hear one another do it. The smallest next move a
listener can make is its own next click. We ask on three time scales whether
the partner's clicking predicts the listener's, beyond the listener's own rhythm.

- **Prediction 1, timing.** The listener's next gap differs from its last gap
  according to where in the partner's rhythm the listener's click falls. An
  animal that avoids clicking over an arriving click, or falls in with it, does this.
- **Prediction 2, pace.** A change in the partner's pace over 10 s is followed
  by a change in the listener's pace over the next 10 s.
- **Prediction 3, pauses.** A pause of the partner is followed within 15 s by a
  pause of the listener more or less often than expected.

## Data and what we have seen

Click times of the tag wearer with depth, from the cue rate study by Marques and
colleagues ([S429C](../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)). The
file holds usual clicks. Codas are left out of it. The four
Dominica dates are the ones where codas heard on both tags fix the clocks (29
April 2014, 19 and 31 March and 1 April 2015, nine tags, six pairs). The offsets
come from codas alone (77, 9, 5, 210 and 64 codas found on both tags, within 0.2 s of one
offset; 078a and 078b share none and are joined through 078c). They were in use here
before these click times were opened.

Before this page we looked at the number of clicks, overlap and gaps, at the
match of depths to the movement files, and at the three scores **on wrong clocks
only**. No score on a true clock was computed. We know the codas and movement of
the same tags well from [heard call](heard-call-plan.md) and
[stillness](stillness-plan.md). They do not contain the outcome here.

The file has 27 more days with two or more tags. Their clocks are not in it, and the
Norwegian pairs with published clocks were often many kilometres apart
([#401](https://github.com/DenisSergeevitch/whales2human/pull/401)). So there is no second
sample here. A prediction that holds stays a finding on four reused dates.

## Rules

*Ordinary clicking.* The three gaps before have a median of 0.25 to 1.5 s and lie
within 30% of it. The partner's last click must have arrived within 1.5 s, after a gap of
0.25 to 1.5 s that is within 30% of the one before.

*Timing.* At each listener click in ordinary clicking whose next gap is below 1.5
times that median, take next gap minus last gap, cut at ±50 ms and centred within the
minute. The position is the time since the partner's last arrived click divided by
the partner's last gap. **Both are known when the listener clicks.** Within each
minute, add up the products of the changes weighted by the cosine of the difference in
position. Any fixed preferred position counts, so the unknown distance between the
whales matters little. Average over assumed delays of −1 to 3 s in steps of 0.5 s.

*Pace.* Every 5 s, log median gap over 10 s minus the same 10 s earlier, at least
eight clicks in each. Correlate the partner's value with the listener's 10 s later.

*Pause.* A gap of 2.5 to 60 s that is at least three times the median of the five
before. Of the partner's pauses that begin while the listener has clicked five times in
5 s, count the share with a listener pause beginning in the next 15 s.

*Comparison.* The same pairs with the partner's clock wrong by ±120 to ±1,190 s in
steps of 10 s (216 wrong clocks). This keeps both rhythms, the dive and the hour, and
breaks only the moment. Express each direction in standard deviations of its own wrong
clocks. Average directions within a date, then dates.

*Decision.* Each prediction is tested on its own.

- Timing holds if the true clock beats at least 99% of wrong clocks (*p* ≤ .01) and
  *p* ≤ .05 with any one date left out.
- Pace and pauses hold in either direction, at *p* ≤ .005 on that side, with *p* ≤ .05
  without any one date. With 216 wrong clocks that means beating all of them.
- Pace counts as **following** only if its score 10 s later is further out than its score
  at the same moment. Pauses count as following only if the score for the 15 s after is
  further out than the score for 45 to 60 s after. Each score is against its own wrong
  clocks. Otherwise the two whales share a change, which is not a response.

Every tag is listener and partner in turn, so "before" and "after" are the same set of
moments here. None of the three can show who answers whom. A pass means coordination.

**Strongest rivals.** Timing: a click of the partner written down as the wearer's own.
It would sit at one exact delay, and we would look for that before any claim. Pace and
pauses: the same prey layer, seabed or dive stage at the same time.

## Sensitivity, measured on wrong clocks only

At a clock wrong by 200 s, 147,811 listener clicks fall in ordinary clicking within 1.5 s of
a partner click. Clicks on 19 March count once per partner.
The next gap differs from the last by 8 to 18 ms (robust standard deviation), with a
median gap near 0.5 s. We planted a sine-shaped adjustment to the partner's rhythm in every
listener gap, at a random wrong clock and with a delay drifting between 0.2 and 1.5 s.

| Planted change of the gap | Eight tries, timing score | Above all 216 wrong clocks |
| --- | --- | ---: |
| 1 ms | −0.06 to 0.77 | 0 of 8 |
| 2 ms | 0.23 to 0.99 | 0 of 8 |
| 3 ms | 0.95 to 2.24 | 7 of 8 |
| 5 ms | 3.66 to 4.75 | **8 of 8** |

The wrong clocks themselves have a standard deviation of 0.35, a 99th percentile of 0.88 and
a highest score of 1.35. So timing can see an adjustment of 3 ms, 0.6% of a gap, if it is
always there. It cannot see 1 or 2 ms, and a response in few clicks would be diluted.

For pace the correlation on wrong clocks is −0.0005 ± 0.013 (standard deviation), so about
± 0.035 is needed. For pauses 25.8% ± 1.4% of partner pauses are followed by a listener pause
by chance, so a change of about four points is needed.

## Run

```sh
python3 -m unittest experiments/test_next_click.py
python3 -I experiments/next_click.py "$D/clall.txt" --calibrate
python3 -I experiments/next_click.py "$D/clall.txt" --score
```

Python 3.12 and NumPy. The file is read only, nothing is written.
