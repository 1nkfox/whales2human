# T-1816 · Plan: does hearing a coda help to forecast what a whale does next? One run, a lead at most

**These dates were already scored for movement. A yes here is a lead, not a confirmation. A confirmation needs 12 to 16 new dates.**

Nothing has been scored. The real pairing of heard codas and movement has never been computed, by this program or by the ones it was calibrated with.

2026-12-23 · plan · @yesetsissenov with Claude (Opus 5.6, Claude Code) · [#1816](https://github.com/DenisSergeevitch/whales2human/pull/1816) · [scorer](listener.py) · [forecast](forecast.py) · [movement](movement.py) · [test output](test.txt) · [replay](../README.md#listener-plan)

## The question

We forecast the next 10 and 60 seconds of a tagged whale's movement from its own past. Then we ask if codas of other whales, heard in the last seconds, still say something about the part the forecast missed. One test covers any reaction, in depth, rotation or course, up or down.

**Nearest work.** [T-1667](../../theories/current/listener-map.md) asked nine sound cues, one at a time, on six dates with two or more tags, for whales at depth and for departures. [T-1577](../../theories/current/next-move.md) asked about deep dives after any coda, the whale's own included. [T-1272](../../theories/failed/overlap-turn.md) ran 65 single movement and reply tests, and [T-1079](../../theories/failed/same-call.md) five scores of alike moves after alike codas. [T-1331](../listener-days/README.md) counted the days a simple test would need. Here there is one score for all cues and outcomes, on 13 dates with one tag each, only for codas of other whales. All of these share our recordings. What would tell a reaction from a shared state is a score that the same whales do not give for codas displaced by minutes, nor for codas heard after the movement.

## What it could find

A made-up "full" reaction lasts 10 s: 0.3 m/s downward, 1.5 times the rotation, a turn of 20 degrees. We planted it in the movement after displaced codas, with some codas missing from the table as in real tables. 100 tries a row.

| Codas answered | p ≤ .05, 13 dates | same without 2 March 2015 | "A lead" (rule below) |
| --- | ---: | ---: | ---: |
| 1 in 3 | 93% | 90% | **82%** |
| 1 in 5 | 88% | 65% | **62%** |
| 1 in 10 | 43% | 33% | 27% |
| 1 in 3, half as strong | 83% | 70% | 66% |
| 1 in 5, half as strong | 47% | 37% | 32% |
| 1 in 3, on half of the dates | 55% | 46% | 37% |
| 1 in 3, up in some whales and down in others | 30% | 28% | 18% |

With 100 tries these figures are good to about 10 points.

**False alarms at p ≤ .05, no reaction planted.** Codas that belong to a whale of another date, so the listener never met the caller: **6.8%** (400 tries). Displaced codas of the same date: 7.3% with every coda listed, 6.7% with some missing (300 each). Displaced codas that mostly follow vigorous movement: up to 9.3% (150). The whole rule for "a lead" fires in 4.3% of never-met tries. So read .05 as about .07.

## Reading, frozen

1,000 streams of codas are scored: the real one and 999 displaced copies. A **place** is the number of streams, the real one included, whose score is at least as high. p = place / 1,000. All limits are whole numbers.

- **A** = place of the main score on all dates. **B** = the same without 2 March 2015 (41% of all moments). **K** = place of the control window on all dates.

Take the first row that fits.

| Case | Words allowed |
| --- | --- |
| Fewer than 11 dates have 999 copies | "Not run." |
| A over 50 | "Not shown." A shared, prompt, full reaction to 1 coda in 3 would have been found in about nine tries of ten. Nothing is said about rarer, weaker or personal reactions, or about any reaction that depends on depth. |
| A at most 50, B over 50 | "Not shown. Rests on one date." |
| A and B at most 50, A not below K | "Not shown. Not separable from a shared state." |
| A and B at most 50, A below K | "A lead: heard codas go with later movement beyond the whale's own past, on dates already looked at." |

- One run, one seed, printed whole. No other outcome, cue, delay or subset. A change makes a new plan.
- The second score is reported beside the main one and decides nothing.
- This is one of about 20 listener tests we prepared together. A p between .0025 and .05 is reported with that sentence.
- No outcome says anything about meaning, or that the caller caused the movement.

## Strongest rivals, not removed

1. **Shared state.** A noise, food or a group about to dive moves caller and listener together. The forecast, the displaced copies and the control window cover this only in part.
2. **Real moments differ from displaced ones.** Codas are heard while whales socialise. The forecast is fitted on the whole record, with shallow moments counted four times.
3. **The listener moved first.** The forecast ends 5 s before the moment, so a movement that began in those 5 s could have come before the coda.
4. **Codas missing from the table.** Near the surface [few are listed](../listing-share/README.md). A missed coda turns a moment with a call into a silent one.

## Two faults found on the way

- **Codas after the tag let go.** On 16 April 2014 the tag of sw106a seems to leave the whale at 30,598 s. 34 of its 54 heard codas and 27 of its 50 own ones are listed later. *Avoided:* only seconds on the whale count (step 3). This leaves 31 of 68 moments on that date. If the tag stayed on, we lose moments but gain no false ones.
- **More false alarms with more dates.** The main score gave 11 to 12% false alarms with 20 or 40 dates, probably because the real stream lies nearer to the listening time than its copies do. *Avoided:* the main score is used on these 13 dates only, with .05 read as about .07. On new dates the second score decides (3 to 7% with 20 or 40 dates).

## What a confirmation needs

New dates that nobody has scored for movement, chosen before any coda is joined to movement.

- **For a full reaction to 1 coda in 5: 12 to 16 dates with at least 90 moments each**, that is 1,100 to 1,450 heard codas and about 155 to 205 tag hours at the rate of these tags. In 12 dates the second score finds it in 79% of tries. With 16 it also beats the control window in 80%.
- For 1 coda in 10: about 45 dates, 4,050 codas, 580 tag hours.
- Uncut sound, every coda marked by a person who does not see the movement, its loudness written down, the caller proven by a second tag or by bearings, and movement at 10 Hz or more. Loudness is known for only 106 heard codas of one present date, so it cannot be used here.

---

# The method, step by step

Written so that a reader with the source files and without our programs gets the same digits. "Second s" is index s of a series that starts at 0. "Seconds a to b" includes both. ln is the natural logarithm. SD divides by n. Real numbers are 64-bit.

## 1. Movement, one value a second

From the `prh` files of [S06 v2](../../SOURCES.md#s06-depth-and-posture) (zip SHA-256 `f624734b…9fd0`). `fs` is the sampling rate, 10 or 12.5 Hz.

- **Ten samples a second.** Sample i (from 0, while i is below the whole part of `length(p)/fs*10`) is the file's row round(i·fs/10), a half rounded to the even neighbour. Drop rows past the end, then drop samples that do not fill a whole second. Second s holds samples 10s to 10s+9. n = number of seconds.
- A sample is **bad** if p, pitch, roll or head is not finite. All four are then set to 0.
- **p** of a second = depth at its first sample. No smoothing, no correction of the zero.
- **Body axis** x = (cos pitch · cos head, cos pitch · sin head, sin pitch). **level** = mean over the ten samples of the first two parts, held as one complex number. **up** = mean of sin pitch.
- **rate**: the other two axes are y = (sin roll · sin pitch · cos head − cos roll · sin head, sin roll · sin pitch · sin head + cos roll · cos head, −sin roll · cos pitch) and z = (−cos roll · sin pitch · cos head − sin roll · sin head, −cos roll · sin pitch · sin head + sin roll · cos head, cos roll · cos pitch). For sample i, c = (x·x' + y·y' + z·z' − 1)/2 with the axes ten samples later. Its value is arccos(c) in degrees, c cut to −1…1. The last ten samples of the record get 0. rate = mean of ten.
- **fine**: second s is fine if 10 ≤ s ≤ n−12 and no sample of seconds s−10 to s+10 is bad.
- From the full-rate acceleration `Aw` (`A` if absent; missing values 0; divided by 9.81 if the median length of the vector exceeds 5), N rows, w = whole part of 10·fs: the running mean at row i covers rows a to min(a+w, N)−1 with a = max(i − floor(w/2), 0). **odba** = |Aw − running mean| summed over the three axes. **jerk** = length of the step from the row before, times fs, 0 for the first row. **roll** = cos(roll), missing roll 0. Row i belongs to second floor(i/fs). Each series is the mean over the rows of the second. Rows after second n−1 are dropped.
- **last deep** = last second with p > 5.

## 2. Forecast from the whale's own past

[forecast.py](forecast.py). It reads no call file. h = t − 5 is the last second it may use. mean(v, a, b) is the mean of v over seconds h−b to h−a−1, cut at the start of the record (0 if nothing is left).

**Depth columns.** 1: p(h). 2: ln(1+max(p(h),0)). 3–11: (p(h) − p(h−s))/s for s = 3, 6, 10, 20, 40, 60, 120, 300, 900. 12: (p(h−10) − p(h−20))/10. 13: (p(h−20) − p(h−30))/10. An index below 0 becomes 0, the divisor stays. 14–17: mean of p over seconds h−s to h, cut at 0, for s = 60, 300, 1200, 3600. 18: seconds since the last p < 3, at most 3600. 19: seconds since the last p > 100, at most 7200. If there was none, count from second −3600. A **dive** is a run of seconds with p > 20. 20: deepest p of the present dive up to h, 0 outside dives. 21–23: of the last finished dive whose last second minus first second exceeds 60: its deepest p, last minus first second, and h minus its last second (at most 7200). Without one: 0, 0, 7200. The dive must have ended before h. 24: p(h) / (column 20 + 10).

**Body columns.** For v = rate, then odba, then jerk, eleven each (25–57): ln(mean(v,0,s)+.1) for s = 5, 10, 20, 60; mean(ln(v+.01),0,s) for s = 3, 10, 40, 120, 300, 900; ln(mean(v,10,20)+.1). 58–62: mean(up,0,s), s = 3, 10, 20, 60, 300. 63: mean(up,10,20). 64–67: root of max(mean(up²,0,s) − mean(up,0,s)², 0), s = 10, 20, 60, 300. 68–71: mean(roll,0,s), s = 5, 10, 60, 300. 72–76: length of the mean axis (level, up) over (0,s), s = 5, 10, 20, 60, 300. 77–83: ln(1+angle) between the mean axes of two windows: (0,3)(3,6); (0,5)(5,10); (0,10)(10,20); (10,20)(20,30); (0,30)(30,60); (0,3)(0,10); (0,60)(60,120). 84: the mean of ln(1+angle) between (s, s+10) and (s+15, s+25) over s = 0, 15, 30, … 105.

The **angle** of axes a and b is arccos(a·b / √(|a|²·|b|² + 10⁻¹²)) in degrees, the cosine cut to −1…1.

**Depth helpers.** Columns 85 and 86 are two forecasts from depth alone, learned from ten whales of the [Gulf of California](../../SOURCES.md#s1514g-gulf-of-california-depths) (Irvine et al. 2019): speed 0–10 s and 0–60 s. Their input is columns 1–24 made from round(max(p,0)/2)·2, because those tags give depth in steps of 2 m (a half rounds to even). Rows without a depth are skipped, depth is made positive downward, a second listed twice keeps its first row, seconds never listed are missing. Moments: every 5 s from second 4,000 while t < n − 72, with depth present at t and no missing second in t−1200 to t+60 (from 0 on). At most 60,000 per whale: `choice(t, min(len(t), 60000), replace=False)` from one `numpy.random.default_rng(1)`, whales in order of their number, then sorted. Then missing depth becomes 0. Weight of a moment: 1/√(moments of the whale).

**Learner.** `HistGradientBoostingRegressor` of scikit-learn 1.10.0 with learning_rate .05, max_iter 300, max_leaf_nodes 31, min_samples_leaf 200, l2_regularization 5, max_features .4, no early stopping, on 32-bit columns in the order above. Seed 0 for the helpers, the mean of seeds 0 and 1 for the forecast. Train with `OMP_NUM_THREADS=1`. Trained twice this way, the forecasts on the 13 tags differed by less than 10⁻¹⁰.

**Training moments** of all 27 tags, codas or not: every 5 s from second 60 while t < min(n − 72, last − 60), seconds t−25 to t+59 fine. last = the smaller of *last deep* and the suspected release minus 30 (release: 106a 30655, 106b 32175, 114b 23390, 119a 33470, 119b 31620, 061b 26830, 078a 35600, 085a 34260, 090b 32485). Tags in order of year and name. Outcomes as in step 5, cut to their .5 and 99.5 percentiles over all 27 tags. Weight (4 if p(t−5) < 30, else 1)/√(moments of the tag).

**Held out.** Seven models. Each leaves out whole dates, together with every date known to share a wearer: {061}, {106}, {119, 091, 097}, {078, 085, 090}, {100, 114, 133, 134}, {103}, {115}. A date is forecast by the model that never saw it. When forecasting, columns stay 64-bit.

## 3. Codas and seconds on the whale

[S19A](../../SOURCES.md#s19a-retagged-deployment), SHA-256 `17b37605…9856`. Rows of sw133b and rows with an empty `Focal` are dropped. The table spells some months in Hebrew, so we take the day of the year from the tag name and the year from the last two characters of `Date`.

- start = `TsTo`, end = `TsTo` + the sum of `ICI1` to `ICI40` (empty = 0), added as decimals and only then rounded to whole microseconds, a half upward. **All later comparisons of coda times are between whole microseconds.**
- **Kind**: 0 if `guy_coda_type` begins with 1+1+3; else 1 if it begins with 5R; else 2 with 4 clicks; else 3 with 6 or more; else 4.
- Per tag, sort all rows by start, end, `Focal`, kind. Drop a row that starts less than 10,000 µs after the row before it in this sorted list, dropped or not.
- `Focal` 0 is **heard**, 1 is the wearer's **own**.
- Keep codas with start ≥ on and end < off. Codas are used as listed.

One tag a date, the one with most heard codas. 24 April 2014 (sw114b) has fewer than 16 moments and is left out.

**Added on 23 December 2026, before scoring:** 13 and 14 dates are both right: 13 dates are scored, while the tags cover 14, because 24 April 2014 only helps to train the movement forecast (its tag lists 22 heard codas, but none of its exchanges gives 16 moments, so it has 0). No rule or number changed.

| Date | Tag | on | off | Heard | Own | Moments |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 14_106a | 9925 | 30598 | 20 | 23 | 31 |
| 2014-04-29 | 14_119b | 0 | 31572 | 40 | 54 | 59 |
| 2015-03-02 | 15_061b | 0 | 26738 | 857 | 406 | 793 |
| 2015-03-19 | 15_078a | 0 | 35538 | 112 | 70 | 102 |
| 2015-03-26 | 15_085a | 0 | 34153 | 227 | 199 | 291 |
| 2015-03-31 | 15_090b | 0 | 32423 | 255 | 40 | 180 |
| 2015-04-01 | 15_091b | 5373 | 29500 | 74 | 54 | 103 |
| 2015-04-07 | 15_097a | 0 | 23060 | 29 | 15 | 41 |
| 2015-04-10 | 15_100b | 0 | 33917 | 115 | 55 | 96 |
| 2016-04-12 | 16_103a | 0 | 22118 | 87 | 47 | 132 |
| 2016-04-24 | 16_115b | 0 | 2908 | 37 | 7 | 38 |
| 2016-05-12 | 16_133a | 0 | 22222 | 20 | 30 | 27 |
| 2016-05-13 | 16_134a | 0 | 13194 | 25 | 17 | 30 |

on and off are the seconds on the whale of [#1632](https://github.com/DenisSergeevitch/whales2human/pull/1632), read from posture and pressure. **until** = the smaller of *last deep* and off − 5.

## 4. Moments

From one stream of heard codas and the wearer's own codas:

1. Sort the ends of heard and own codas together. Cut the list where the next end is more than 60 s later. Each piece is an **exchange**.
2. In an exchange with first end a and last end b, take t = floor(a)+5, then every 5 s while t < floor(b)+6 (a and b in seconds).
3. Keep t ≥ 40, t+60 < min(n − 12, until), and seconds t−25 to t+59 all fine.
4. Drop the exchange if fewer than 16 are left.
5. Put all exchanges together, lower each t to a multiple of 5, keep each value once, sort.
6. Keep t ≥ on+45 and t+65 < min(off, until). On 15_078a second 3999 has a false jump in depth: drop t with t−10 ≤ 3999 ≤ t+31.

The last column of the table is this count at the true times, 1,923 in all. It uses calls and coverage, no movement score. It is the **cap** of the date, everywhere below and in the tests too.

## 5. Outcomes and columns at a moment t

R(a,b) and Up(a,b) are the means of rate and up over seconds t+a to t+b−1. Counts "in [a,b)" are of codas with t+a ≤ time < t+b.

- **Outcomes:** (p(t+10) − p(t))/10; ln(R(0,10)+.1); ln(angle+1) between the mean axes over (−15,−5) and (0,10); (p(t+60) − p(t))/60. **Forecast:** the four numbers of step 2.
- **Past, 11 columns:** v = (p(t−5) − p(t−15))/10; (p(t−15) − p(t−25))/10; ln(R(−15,−5)+.1); ln(R(−25,−15)+.1); Up(−15,−5); D = ln(1+max(p(t−5),0)); D²; v·D; min(p(t−5)/50, 6); own ends in [−15,0); ln(1 + own ends in [−65,−5)).
- **Recent:** ln(1 + heard ends in [−65,−5)).
- **State, 15 columns:** E = ln(1+max(p(t−8),0)); E²; min(p(t−8)/50, 6); 1 if any own end in [−8,0); own ends in [−15,0); ln(1 + own ends in [−65,−5)); then from the layers of seconds t−5 to t−1: mean listed share, smallest listed share, part in layers 0–1, part in layers 3–4; then the first five past columns.
- **Rate:** ln(1 + heard starts in [−30,0)).
- **Layers** by p: 0 below .5 m, 1 from .5, 2 from 2, 3 from 200, 4 from 400. **Listed shares**, rounded to four places, are .2250, .4668, .8151, .6585, .0824, except 14_119b .2250, .2131, .9709, .6585, .0824; 15_078a .2250, .4668, .8151, .6585, .0191; 15_090b .6561, .8138, .9908, .8656, .0405; 15_091b .0836, .4668, .9592, .8284, .0824; 16_133a .2250, .4668, .8151, .3196, .0108. They come from pairs of tags that hear the same whales and say how often a tag lists a coda at that depth.
- **Ten cues.** Heard codas sorted by end, then start. n = heard ends in [−5,0). L = the last coda with end < t, present only if n > 0. Columns: n > 0; max(n−1, 0); t − end of L in seconds; duration of L; kind of L is 0; is 1; is 2; is 3; kind of L equals that of the coda just before it in the list, however old (false if there is none); kind of L equals that of the last own coda (same order) with end < t−5 (false if none). Without L all ten are 0.
- **Five timing cues at a time T.** j = heard codas with end ≤ T, d = T − the latest such end. Columns: more codas have start < T than end ≤ T; 0 ≤ d < 1; 1 ≤ d < 2; 2 ≤ d < 4; 4 ≤ d < 8. **Now** is T = t. The **control window** is T = t + 71: codas that ended 3 to 11 s after the last second of the longest outcome.

## 6. Scores of one stream

The dates stand below each other. m_d = moments of date d, **weight** w_d = min(1, 400/m_d). z(x) = (x − mean)/(SD + 10⁻⁹) of a column over all rows, unweighted.

**Leftover**, for a baseline of columns A:

1. Cut each outcome to its 1st and 99th percentile over all rows (linear interpolation, numpy's default).
2. Design M = a column of ones, then z(A). For each date fit the outcomes on the other dates: solve (Σ w_d MᵀM + ridge) B = Σ w_d MᵀY, with ridge 10⁻⁶ for the ones and 1 for every other column. R = Y − M B on the date left out.
3. On each date and outcome: (R − mean R)/√(mean R²). The divisor uses R before its mean is taken off.
4. C = the 4×4 correlation matrix of all rows, unweighted, plus .05 on the diagonal. Multiply the rows from the right by the lower Cholesky factor of C⁻¹. This is r.

**Date sums**, for cues c and a small number q: c ← z(c), then c ← c − M·(MᵀWM + qI)⁻¹MᵀWc, W the date weights. For each date, cue and outcome: U = Σ c·r, V = Σ c²·r². Then Z = (Σ_d w_d U)² / (Σ_d w_d² V + 10⁻⁹).

- **Main score.** Baseline: past, recent, forecast (16 columns). Cues: the ten. q = 10⁻⁹. Score = sum of Z over 10 cues and 4 outcomes.
- **Second score.** Baseline: state, rate, forecast (20 columns). Cues: the five timing cues now, and a sixth = the sum of the last four of them. q = 10⁻⁶. Three parts: **sum** = Z over the first five cues and all outcomes; **on** = Z of the sixth over the outcomes; **ownon** = for the sixth cue, over dates and outcomes, the sum of the terms U²/(V + .01·V̄_d + 10⁻⁹), each single term cut to at most 25 before adding, V̄_d the mean of V on that date over six cues and four outcomes.
- **Control score.** The same three parts with the timing cues of the control window.
- **Without 2 March 2015:** take the date out of every stream and do all of step 6 again.

**Places.** Each number is turned into whole millionths, floor(10⁶·x + ½). Place of the main score = streams with a value ≥ the real one's. For the second and the control score, each stream gets its place in each of the three parts among all streams; multiply the three places; the place of the real stream is the number of streams whose product is ≤ its own.

## 7. Displaced copies

For each date one generator `numpy.random.default_rng([20270101, YYYYMMDD, 0])`. Draws in this order:

1. **Shift**, up to 200 draws: s = `integers(60000000, 600000001)` µs, then sign plus if `integers(0, 2)` is 1, else minus. Move every heard coda of the date by s. Keep those with start ≥ on and end < off. Accept if at least 3 are kept and 10 × kept ≥ 7 × all. In tests also: the copy must be at least 60 s from the true place. That is checked first, and a refused shift counts as one of the 200.
2. Find the moments (step 4) with the wearer's own codas where they are. If fewer than 16, go back to 1.
3. a = `integers(0, max(moments − cap, 0) + 1)`. Keep moments a to a + cap − 1.

Repeat until 999 copies stand, at most 6 rounds of 1 to 3 per copy wanted (5,994). If 200 draws give no shift or the rounds run out, the date is left out of everything. The real stream keeps all its moments. Copy k is made of the k-th copies of all dates. We ran this step (`listener.py copies`): all 13 dates give 999 copies.

## 8. Tests without the real pairing

`listener.py test` lets a displaced stream play the real one. Worlds 1, 4, 7, … plant nothing, worlds 2, 5, … a reaction to 1 coda in 3, worlds 3, 6, … to 1 in 5. For each date `default_rng([seed, YYYYMMDD, k])`, draws in this order:

1. Shift of the played stream as in 7.1, then its moments; again if fewer than 16, at most 40 times. Then 7.3.
2. Its copies: 7.1 to 7.3, shifting the codas kept in the played stream. Both the played stream and every copy are at least 60 s from the true place.
3. If planting: `random(number of codas)`, one for each heard coda kept in the played stream, in the sorted order of step 3; a coda is answered if below the share (1/3 or .2). z = its end rounded up to a whole second; keep on+20 < z < off−20. Then `choice([-1, 1], number kept)` gives the side of each turn. Seconds z to z+9: a = .3 and rate, odba and jerk times 1.5, once even where reactions overlap. Depth gains g with g(0) = 0 and g(s) = a(s−1) + e^(−1/300)·g(s−1). level is multiplied by e^(iφ), φ(s) = sum of ±20° over all z ≤ s; two reactions in one second both turn. Forecast, outcomes and every other column are made from this altered record. Moments and copies stay.

## Checked before freezing

- **From the words alone.** A second agent (Claude Opus) had this text, the source files and the trained models, but none of our programs. Its scorer gave the same counts, all 84 scores of the six test worlds to the printed four decimals, and all 36 places. It named ten phrases that could be read in two ways. They are now settled in the text, without a change of the program. It built the movement series and the forecast columns itself. It did not train the forecast.
- **Same instrument as in the power table.** The table comes from our calibration program. On the same streams the published scorer gives its seven scores to 12 digits, with and without planted reactions. It differs in four small things: times are whole microseconds (this brings back one own coda of sw078a that starts exactly 10 ms after another), the listed shares are rounded, the draws come in another order, and a planted change of depth also reaches the state columns.
- **The published scorer itself,** every coda listed, 199 copies, 200 tries each: 6.5% false alarms with nothing planted, 97.5% found with 1 coda in 5 answered, 100% with 1 in 3. The rule for "a lead": 1%, 67.5% and 94.5%. The planted rows are higher than in the table above because there some codas are missing.

## Guards

- `real` runs only with `--plan-commit` and the full hash of a commit that is on a remote branch and holds this plan and these three programs byte for byte. It refuses if a result exists.
- Every other command moves every coda by at least 60 s before any score.
- **Before the real run, `listener.py test` must print [test.txt](test.txt) again.** If a digit differs, do not run.
