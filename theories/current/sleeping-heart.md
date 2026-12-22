# T-NNNN · The heart of a sleeping sperm whale, seen in its tag

**Every sleeping whale we could look at carries a beat of 11 to 16 a minute, and it behaves like a heart.** It is there in all 28 rests of seven tags that were kept apart, by a method built on an eighth tag. Each beat pushes the body by about a thousandth of g, in a shape that repeats. Two whales that sleep side by side at the same moment beat at different rates. The beat is not in the water pressure, not in the compass of the tag, and it does not run on at that rate when the whale is awake. A paper of 2026 calls the heart rate of diving sperm whales unknown. We found no earlier measurement. **This is indirect.** It is a push on the skin and no electrocardiogram, on five whales, by one method on one kind of tag.

![Push on the body in 40 s of a rest, and the rate of every rest by tag](../../experiments/sleeping-heart/results/heart.png)

2026-12-23 · planned on held-out tags · @boris-timofeenko · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · follows [T-1621](https://github.com/DenisSergeevitch/whales2human/pull/1621) · [Plan](../../experiments/sleeping-heart/plan.md) in [420b947](https://github.com/boris-timofeenko/whales2human/commit/420b9474f11f9ee1207f3b4398e4eeb3ba92a4a6), after one tag and before the other seven were looked at · [Output](../../experiments/sleeping-heart/results/)

## Why look

[Videsen and colleagues 2026](https://doi.org/10.1111/nyas.70289) wonder whether males time their slow clicks by their heart. They write that the heart rate of diving sperm whales is unknown, guess about 6 a minute from smaller animals and ask for tags that can measure it. [Czapanskiy and colleagues 2022](https://doi.org/10.1242/jeb.243872) read the heart of a blue whale from the accelerometer of a tag while it kept still. Sperm whales hang motionless under the surface for 10 to 25 minutes ([T-1621](https://github.com/DenisSergeevitch/whales2human/pull/1621)). So the answer might lie in open data.

## The planned tests

The method was built on sw15_078a, three rests. Then 28 rests on seven other tags were opened once.

| Test | Asked | Found |
| --- | --- | --- |
| 1. A beat, above 99% of shuffled copies | 80% of rests | **28 of 28** |
| 2. Rates of one tag agree better than those of different tags | p < .05 | **p = .0001** |
| 3. The push has a fixed shape, above the best of 100 copies with random phases | 80% of rests | **24 of 28** |
| 4a. No link with water pressure at the beat | 80% of rests | **27 of 28** |
| 4b. Two whales asleep at the same time do not beat together | 7 of 9 common rests | **9 of 9** |
| 5. The rate climbs through a rest, as in blue whales | p < .05 | **no**, p = .34, 11 of 27 rests |

The plan asked for 1, 3 and 4 and one of 2 and 5 to speak of a heartbeat. That is met. The climb seen on the first tag does not hold in others.

| Tag | Whale | Rests | Beats a minute |
| --- | --- | ---: | --- |
| 078b, 19 March 2015 | NALGENE | 3 | 10.8 to 10.9 |
| 078a, 19 March 2015, first tag | FORK | 3 | 11.0 to 11.2 |
| 090b, 31 March 2015 | FORK | 5 | 11.3 to 12.4 |
| 085a, 26 March 2015 | FORK | 4 | 12.8 to 14.1 |
| 100b, 10 April 2015 | SOPH | 4 | 12.8 to 13.9 |
| 114a, 24 April 2014 | SOPH | 1 | 14.7 |
| 090a, 31 March 2015 | PINCHY | 5 | 13.9 to 14.9 |
| 100a, 10 April 2015 | LAIUS | 6 | 14.5 to 16.3 |

**Eight tags are five whales.** Four of them are new against the first tag. The rate of one whale changes from day to day: FORK has 11, 12 and 13.

## Trying to break it

- **Waves.** They would push two neighbors alike. In the common rests PINCHY and FORK beat at 14.9 and 12.4, 14.6 and 11.4, 14.3 and 11.5 and so on, LAIUS and SOPH at 16.0 and 13.3. The two records do not run together at any small lag. Pressure, which feels waves, has no such rhythm.
- **The electronics of the tag.** A pulse of the tag would go on when the whale wakes. Looked at afterwards in windows of 4 minutes: asleep a beat is found in 60 to 100% of windows, and 67 to 100% of these lie within 10% of the usual rate. Awake something periodic is found in about half of the windows, strokes for the most part, and only 7 to 33% of these lie there. The compass of the same tag shows nothing while the whale sleeps.
- **Slow movements of the tail.** The push has the same shape over three axes, within a tenth of a second, for a quarter of an hour. In different rests of one tag the mean shapes are alike (r .74 to .93). We know of no such stroke. This rival is unlikely and not excluded.
- **The method.** A second program without a filter or autocorrelation agrees within one beat in 24 of 28 rests, as the plan asked. But by its own test it finds a beat in only 19. It misses all five of 090b and all but one of 100b, where the push is weakest. So on two tags we depend on the first method.

**Size.** In mammals larger bodies have slower hearts. The spacing of pulses in clicks tells the size of a sperm whale. The largest of the five, NALGENE (3.9 ms), has the slowest beat, 10.9, the smallest, LAIUS (3.2 ms), the fastest, 15.7. The rank correlation is −.70. With five whales that is a hint (p = .19).

## What it means

- A female or young sperm whale asleep at 10 to 20 m, holding its breath, beats at 11 to 16 a minute. The guess of 6 was for deep dives and larger males. The two do not contradict each other.
- **It can be measured from tags that exist.** Old records of resting whales may hold more hearts. Faster sampling than 10 a second should show them better.
- For this project: the movement of a resting whale is not silence. Small regular pushes of 1 mg are its own body. Tests that look for a reaction in the accelerometer must reckon with them.

## What to test next

1. Tags of other teams, on resting sperm whales, by the program as it stands: a beat between 8 and 20 a minute in 80% of rests of 500 s.
2. An electrode and an accelerometer on one whale. Only that would prove it.
3. The heart in a deep dive, during the still glides on the way down. If it falls to about 6, the guess of 2026 was right.

## Limits

- Indirect, five whales, one place, one kind of tag, 10 samples a second. What the heart does faster than 4.6 times a second is lost.
- The rests were chosen by posture. Whether the whales sleep is not measured.
- The rule of the peak and the test of shape were changed on the first tag, before the others were opened. The plan says so.
- We searched for earlier measurements and found popular pages without a source. Old whaling or stranding records may hold one that we missed.

## Credit

Tags and movement data: Jacobs, Gero, Malinka, Tønnesen, Beedholm, DeRuiter and Madsen, [S06](../../SOURCES.md#s06-depth-and-posture), CC BY 4.0. Names of whales and pulse intervals: [S19A](../../SOURCES.md#s19a-retagged-deployment). An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
