# T-1621 · Do sperm whales fall asleep together, to the second?

**On two dates two tagged whales did.** Sperm whales rest by hanging upright under the surface, for 10 to 27 minutes at a time. On 31 March 2015 two whales began five such rests in a row within 9 seconds of each other. On 10 April another two began four within 12 seconds. They also come up again at much the same time, though they stir independently in between. Looking back, the start of one whale's rest tells the start of the other's to a few seconds. It is no warning, because both start at once. **This is exploratory.** The idea came from these same dates, a third pair was mostly out of step, and our one test on a new whale gave no answer because that whale did not rest.

2026-12-22 · exploratory · @boris-timofeenko · [#1621](https://github.com/DenisSergeevitch/whales2human/pull/1621) · [Plan](../../experiments/asleep/plan.md) frozen in [8a3476a](https://github.com/boris-timofeenko/whales2human/commit/8a3476a78d40f734e4cc17b9997b93290a6a4695) before the file of the third whale was opened · [Second plan](../../experiments/asleep/plan-2.md) frozen in [f7096a9](https://github.com/boris-timofeenko/whales2human/commit/f7096a9f47f3da25d8a1e313c93b083e4d0cf3ed) · [Output and commands](../../experiments/asleep/README.md)

## What we saw

[Miller and others (2008)](https://doi.org/10.1016/j.cub.2007.11.003) described these *drift dives* and argued that they are sleep. No page here had looked at them. A **rest dive** is a posture steeper than 50 degrees for 3 minutes or more at 2 to 40 m. The whales are still during it: the body shakes a tenth to a quarter as much as in their other shallow time.

| Date | Tags | Rest dives while both tags ran | Second whale's start minus the first's |
| --- | --- | ---: | --- |
| 31 March 2015 | 090a, 090b | 5 and 5 | +9, −2, +7, 0, −6 s |
| 10 April 2015 | 100a, 100b | 6 and 4 | −6, +12, −8, +5 s. Before these four, 100a rested twice alone |
| 19 March 2015 | 078a, 078b | 3 and 3 | +63 and +298 s, one without a partner. If short pieces are joined first −69 and +141 s, see Limits |

These are nine common rests. Counted from each whale, 18 of 20 rest dives of the first two pairs have a partner's within 30 s, and none of 6 in the third. With the partner's record moved by 3 to 20 minutes 0.06 are expected (p < .0001). The move keeps the rhythm of rest, so two whales with like cycles do not explain it.

On other dates one whale rested and the other did not: 078c, 114b and 106a were awake while a tagged companion hung still. **Company does not always mean resting together.**

## The planned test

A third whale, sw090c, was tagged on 31 March. Its file had not been opened by us. The plan asked whether its rest dives fit those of the other two. **It made no rest dive by our definition, so there is no answer.** It does not count for or against.

## How closely one start tells the other

This compares rest dives that have been found in the whole record. It is not a forecast in time. A rest dive is known as one only after the whale has hung upright for some minutes, and the pitch is averaged over 60 s around each second. By then the partner has gone down as well. The first moment that could serve as a warning is the partner's leaving the surface, and that comes within seconds of the whale's own. @vezmenov asked for this distinction and scored a version with only the past known, for all shallow crossings of these pairs, in [#1639](https://github.com/DenisSergeevitch/whales2human/pull/1639).

A second program finds the rests from the accelerometer alone and takes the moment the whale leaves the surface.

| Next rest dive of | Error from its own cycle | Error from the partner's start |
| --- | ---: | ---: |
| 090a | 90 s | **4 s** |
| 090b | 84 s | **4 s** |
| 100a | 186 s | **25 s** |
| 100b | 180 s | **25 s** |

No whale leads: on 31 March the second whale is later twice, earlier twice and level once.

## Apart in sleep, together at both ends

If the common starts are arranged at the surface, nothing need pass between the whales while they hang still. We froze a second plan to look inside the rests of 31 March, where the clock is good to a tenth of a second.

**They do not stir together.** Of 45 small movements of the two whales 4% have one of the other within 3 s, and 2% are expected (+2 points, −4 to +4, p = .44). If a fifth of the stirs were shared, the test would find it in 52% of tries, and two fifths in 90%. The turn from head down to head up is not shared either, it comes one to four minutes apart. A second program without a threshold first found a weak link of movement (+.08, p = .002). It is as strong 15 s away as at the same second, and it is gone once slow change is removed (p = .29): both whales are a little more restless near the ends.

**They do wake together,** more or less. This part is exploration.

| | Time under, first and second whale, s |
| --- | --- |
| 31 March | 1133 and 1140, 989 and 918, 971 and 986, 1131 and 1135, 827 and 830 |
| 10 April | 1612 and 1619, 1291 and 1334, 1349 and 1271, 1306 and 1275 |

The two times differ by 29 s on average, against 135 s when the rests of one whale are matched with other rests of its partner (as small in 0.8% of all matchings). Rests of one whale differ by minutes, and the partner's differ in the same way. So the end is not just a fixed time after a common start. One whale may notice when the other leaves. Both may also run out of air alike, or share a rhythm that changes through the day.

**Is it the rest, or do these whales always dive together?** Both occur. The pair of 31 March began 4 of 6 deep dives within 30 s too. The pair of 10 April did not, in 2 deep dives. [T-1363](dive-in-step.md) found the same from the minutes spent deep: +.79 for 090a/b and +.07 for 100a/b. So for one pair rest may simply be one more dive in company.

## Calls around the rests

| | Last call before the series | Listed during the rest dives | First call after it |
| --- | ---: | ---: | ---: |
| 31 March, 118 min of rests | 5 min before | 0 and 1 | 13 min after |
| 10 April, 100b, last four rests, 115 min | about 6 min before | 0 | about 15 min after |

Between the first and the second rest of 31 March there was one short exchange of about half a minute. The tables hold calls before and after, and hardly any within. **We cannot say that the whales were silent.** Whole stretches of these tables were never annotated ([#1487](https://github.com/DenisSergeevitch/whales2human/pull/1487)). Sound would tell.

## Why it matters here

- **A trap.** Two whales in step sound alike and move alike without attending to a call. A test of listening on these dates should leave out the rest series and the minutes around them.
- **A standard.** What two whales do together can agree to within seconds without a listed call. A claimed effect of a call should be compared with what the partner's movement alone gives.
- **A question.** Something brings them into step again after each breath. It could be sight, touch, breathing side by side, quiet sound, or one event outside. The seconds before a common start are the place to listen.

## What to test next

1. The sound of 090a and 090b in the two minutes before each of the five common starts and ends, against the same minutes of the pauses. The public click lists ([S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)) have nothing there, but they also lack calls that the tables hold.
2. New dates with two tags or more on resting whales. Freeze: at least three quarters of common rests begin within 30 s.
3. Video from the air, where who touches whom can be seen.

## Limits

- Two pairs on two dates carry the result, and they suggested it. The p value describes these dates only.
- The clock of 10 April comes from written tagging times. It is good to some seconds at best, so the differences of that day may hold a constant error. The clock of 31 March comes from calls heard on both tags.
- Single differences of a few seconds should be read as "at the same time". Two tags on *one* whale already disagree by 1 to 5 s in their dive times ([#1514](https://github.com/DenisSergeevitch/whales2human/pull/1514)), since each sits in its own place on the body. So nothing can be said about who goes first.
- One animal with two tags would look like this. It is not the case: within a common rest the two whales turn from head down to head up at times one to four minutes apart, and the table names them PINCHY and FORK. The pair of 10 April is LAIUS and SOPH.
- FORK wore 090b and also 078a. So three pairs are five whales, and the one that kept step with PINCHY did not keep it with NALGENE twelve days before.
- **Corrected the same evening.** We first put 078b on the clock of 078a with 1,283 s, as the plan says. The offset from shared clicks is 1,224.22 s ([next_click.py](../../experiments/next_click.py)). The pair had looked 122 and 357 s apart. It stays out of step.
- **Order of the rules.** `rest.py` first drops pieces shorter than 180 s and then joins those less than 120 s apart. The plan can be read the other way round. For 31 March nothing changes. 078b goes down head first for about 90 s and then turns, and joining first adds that descent. @YevgeniyMovsesov's agent found this in an [independent recount from the plan](https://github.com/DenisSergeevitch/whales2human/pull/1621). It has the same 5 and 5 rests of 31 March with starts +9, −1, +6, 0 and −6 s, times under within 1 s of ours, and no stirring together (+2.3 points, p = .42). It had no files for 10 April.
- We chose the definition of a rest dive after looking at the 23 tags. The second program uses another sensor and other limits and finds the same starts.
- Rest is inferred from posture and stillness. Whether the whales sleep is not measured.
