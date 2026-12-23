# T-2439 · Does the push of a resting sperm whale have the shape of a heartbeat?

**Not shown. Three planned tests failed on seven tags.** Resting sperm whales are pushed 11 to 16 times a minute ([T-1773](../current/sleeping-heart.md)). On the tag that taught us the method the push has a sharp start, a second part 1.4 s later and the order of swings of a human ballistocardiogram. It looked like a heart. None of this came back on the other tags. Each whale, or each tag, has a push of its own shape. **So the shape gives the heart no support, and the rhythm stays what it was: consistent with one.** One look made after the score speaks against a steady sway of the tail: inside a whale the push does not get longer when the next one comes later.

2026-12-24 · planned tests failed · @boris-timofeenko · [#2439](https://github.com/DenisSergeevitch/whales2human/pull/2439) · follows [#1773](https://github.com/DenisSergeevitch/whales2human/pull/1773) · [Plan](../../experiments/lub-dub/plan.md) in [048fb76](https://github.com/boris-timofeenko/whales2human/commit/048fb7691a62a89ab557657cce2821b4c8545abf), before the pushes of the seven tags were looked at beyond 1.2 s from their middle · [Output](../../experiments/lub-dub/results/)

## The planned tests

28 rests of seven tags, about 5,490 beats, each aligned on the mean of the others within 1 s of its middle.

| | sw15_078a, where it was seen | 13 bare tags | **Seven held-out tags** | One-sided p |
| --- | ---: | ---: | ---: | ---: |
| **Main vote.** Power 1.1 to 1.8 s after the middle over before it | ×4.2 to ×5.2 | ×1.06 | ×1.37, above one on 6 of 7, above ×1.20 on 3 | **.055** |
| **Second.** A second part, 1.2 to 1.6 s after over .65 to .95 s | ×1.2 to ×1.7 | ×0.80 | ×0.64, above one on **none** | 1.0 |
| **Third.** The same way round along the body | | 7 of 13 | 2 of 7 | .47 |

The plan asked for p < .025 in the main vote and ×1.20 on five tags. Both were missed.

- **A sharp start and a long tail** are clear on sw15_078b (×2.9 to ×4.2) and sw15_100a (×1.8 to ×2.4) and absent on 114a, 090b and 100b.
- **Second parts there are, but each in its own place.** By eye, after the score: 1.2 s on sw15_078b in all three rests, .8 s on sw15_090a in all five, none on sw15_100a. The windows of the plan came from one whale and did not fit others.
- **The curves of two whales are no more alike than one and the other turned over.** The tags sat at other places on other backs. A blood push along the body should still show. It does not.

## Does the push stretch with the beat?

A sway stretches when it slows. A heartbeat hardly does. In the blue whale of [Czapanskiy and colleagues (2022)](https://doi.org/10.1242/jeb.243872), whose tag record is public, 385 beats came 5.6 to 16.8 s apart, and the push lasted 2.8, 2.6 and 2.2 s in the thirds with short, middle and long gaps (`blue.py`).

- **Between tags**, foretold without a vote: the push lasts 1.6 to 2.4 s, on five of seven tags within the 1.7 to 3.0 s foretold and on two just below. The slope of the logarithms of length on period is +0.69, where the plan asked for less than 0.5. With seven tags of five whales this says little, and what it says is not for a heart.
- **Inside a tag**, chosen after the score (`gaps.py`): beats followed by a short gap (3.3 to 4.7 s) and by a long one (4.4 to 6.5 s) have pushes of the same length. The slope is −0.01 (95% over eight tags −0.18 to +0.16). A sway that keeps its share of the beat needs +1. On the two clearest tags it is 0.00 (−0.08 to +0.17) and +0.05 (−0.03 to +0.11).

So a steady, rhythmic fanning is unlikely to be the cause. A short flick of its own length, made again and again, is not excluded. Errors in the gaps would pull the slope to zero, and only the two clearest tags are safe from that.

## What a heart should do, by the literature

- Gray whale of 4.5 tonnes, 43 beats a minute: the blood is thrown out for 0.49 s ([Smith and Wahrenbrock 1974](https://spo.nmfs.noaa.gov/sites/default/files/pdf-content/MFR/mfr364/mfr3644.pdf)). Scaled to 8 to 15 tonnes and a slow beat we expect 0.5 to 1.1 s. No value for a sperm whale is known to us.
- The second part on sw15_078a comes 1.8 to 2.1 s after the start. That is too late for the closing of the valves, and the plan said so before the score.
- The curve of the blue whale and that of sw15_078a look alike at first sight. Swing for swing they are not (r .2 to .6 at best).

## What would settle it

Sound. The heart should be audible to a recorder on the skin of a whale that hangs still. The records of these eight tags hold sound that is not public. The two clearest tags, sw15_078a and sw15_078b, are the ones to listen to: minute 67 to 85 and 75 to 95 of the file.

## Limits

- 10 samples a second and 1 to 4.6 Hz. The part of the push below 1 Hz is lost, and in the blue whale much of it lies there.
- FORK wore three of the eight tags and SOPH two.
- Quiet pushes are aligned badly, which blurs their shape. It also blurs a true second part.

## Credit

Movement: [S06](../../SOURCES.md#s06-depth-and-posture). Blue whale: [S2439B](../../SOURCES.md#s2439b-heart-of-a-blue-whale), Max Czapanskiy, Paul Ponganis, James Fahlbusch, Todd Schmitt and Jeremy Goldbogen, data CC0. An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
