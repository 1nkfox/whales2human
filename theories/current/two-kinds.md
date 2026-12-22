# T-NNNN · Do coda "vowels" jump or slide with depth?

**The `a` sound itself rises with depth.** We saw this in three tagged whales and then tested it on six others with a rule fixed beforehand. It repeated. From 10 to 100 m the loudest frequency of an `a` coda rises by about 9% (3 to 16%). Below 30 m the rise is weaker and not certain. **Whether clicks jump or slide between `i` and `a` stays undetermined.**

2026-12-22 · exploratory, on reused recordings of nine whales · @solucas1 with Claude Code · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · [First plan](../../experiments/two-kinds-plan.md) (4e09c530f) and [follow-up plan](../../experiments/two-kinds-follow-plan.md) (480f83fec), each committed before its score · [Output](../../experiments/two-kinds-output.txt) · [Replay](../../experiments/README.md#t-NNNN-two-kinds)

## The question

[Beguš et al. 2025](https://doi.org/10.1162/OPMI.a.252) sort coda clicks into two classes. A click is `i` if a peak finder returns two or more spectral peaks between 1 and 10 kHz, otherwise `a`. They call the two patterns "recurrent and discrete". A count of peaks is discrete whatever the sound does. `a` is common at depth and `i` near the surface ([T-345](ship-noise-vowel-audit.md)). So the two classes could be one sound that slides as the whale sinks, cut in two by the count.

## First test: undetermined

We placed each click on a line from the whale's own surface sound (under 5 m, score 0) to its own deep sound (30 m and deeper, score 1). Then we looked where the score changes. Two kinds predict few clicks between .3 and .7. A slide predicts many.

| Whale | Range | Clicks, codas, bouts | In the middle | Two kinds predict | A slide predicts |
| --- | --- | --- | ---: | ---: | ---: |
| ATWOOD | 21 to 43 m | 102, 19, 8 | 18.6% | 5.2% | 36.8% |
| FORK | 21 to 27 m | 65, 13, 4 | 80.0% | 0.3% | 67.8% |
| PINCHY | 16 to 21 m | 45, 9, 3 | 64.4% | 2.4% | 54.5% |

The index K, 0 for two kinds and 1 for a slide, is **0.94 (95% 0.54 to 1.23)**. The rule asked for a lower end above 0.6 and no whale on the other side. ATWOOD leans to two kinds, so the verdict is **undetermined**.

FORK and PINCHY look like a slide. But the clicks in the middle are nearly all labelled `a`: 97 of 100 by hand, none `i`, 3 without a label. They do not lie between `i` and `a`. They are `a` clicks that differ from the deep `a`. Our line mixed two things, the class and the depth.

## Follow-up: the `a` sound rises with depth

In the three whales the loudest frequency of `a` codas rose with depth inside each coda type. We fixed a test for the wearers not used so far and scored it once. The slope is the change in ln(frequency) for one unit of ln(1 + depth / 10 m), with one level for each tag and coda type.

| Whale | `a` codas | Slope |
| --- | ---: | ---: |
| JOCASTA | 47 | +0.072 |
| TBB | 47 | +0.021 |
| SAM | 38 | +0.078 |
| FRUIT | 26 | +0.069 |
| LAIUS | 20 | +0.023 |
| SOPH | 14 | +0.007 |
| **Weighted mean** | **192** | **+0.053 (95% +0.017 to +0.089)** |
| Known whales: ATWOOD, FORK, PINCHY | 401 | +0.040, +0.090, +0.085 |

The rule asked for an interval above 0, a mean of at least 0.036 and at most one whale below 0. All held: **repeats**. On made-up sound this rule passed in 0.7 to 1.8% of tables with no rise. It passed in 62 to 79% with a rise of 0.072. LADYO was in the plan, but its seven codas span too little depth to count.

The medians show the same over all nine whales and LADYO (after the score):

| Depth | `a`, loudest frequency | Codas, whales | `i` | Codas, whales |
| --- | ---: | ---: | ---: | ---: |
| 0 to 5 m | 5.2 kHz | 8, 4 | 4.0 kHz | 142, 6 |
| 5 to 10 m | 5.7 kHz | 34, 5 | 3.8 kHz | 73, 5 |
| 10 to 20 m | 5.8 kHz | 105, 5 | 3.7 kHz | 88, 5 |
| 20 to 30 m | 6.1 kHz | 18, 3 | 3.7 kHz | 9, 2 |
| 30 to 50 m | 6.3 kHz | 32, 5 | 4.9 kHz | 2, 2 |
| 50 to 100 m | 6.5 kHz | 146, 10 | 6.9 kHz | 2, 2 |
| 100 to 200 m | 6.7 kHz | 194, 9 | 6.6 kHz | 21, 5 |
| over 200 m | 6.9 kHz | 63, 8 | 7.1 kHz | 6, 1 |

`i` does not rise with `a` down to 30 m. There its slope is negative in all three whales with enough codas. An `i` click has two peaks, and which of them is louder can switch, so read this column with care. This was not planned.

The authors report one correlation of depth with the spectral peak over both classes (r = .59) and expect it from an air sac that shrinks under pressure. More `a` at depth would give such a correlation alone. Our test holds the class and the coda type fixed.

## What we tried against it

- **Depth range.** At 30 m and deeper the mean is +0.033 (−0.004 to +0.071). The rise is clearest where shallow codas take part. On `5R1` alone, all of them deep, it is +0.027 (−0.030 to +0.084). `1+1+3` alone leaves two whales, too few for an interval that says anything.
- **Uneven whales.** TBB, LAIUS and SOPH show little. Equal weights give +0.045. Without any one whale the mean stays between +0.043 and +0.060 and its interval above 0. JOCASTA has the most depth range and a third of the weight.
- **Another measure.** The frequency centroid gives +0.042 (+0.013 to +0.072). SOPH is then below 0.
- **Runs of alike codas (after the score).** With the sounds rotated and flipped inside each tag and type, so that their order is kept, p = .0004.
- **Time and loudness (after the score).** With time in the record held fixed inside each cell: +0.064 (+0.016 to +0.112), five whales. With loudness held fixed: +0.054 (+0.009 to +0.100), five whales.
- **Labels (after the score).** Where the automatic label is `a` too: +0.060 (+0.017 to +0.102), five whales.
- **FORK on two other days:** +0.126 on 52 codas.
- **The first test.** Middle limits of .25 to .75 or .35 to .65, ends at 3 and 40 m, one value per coda and codas without first clicks all stay undetermined. A wider range (chance .1 to .9) or leaving out ATWOOD gives "slide". An axis borrowed from the other whales fails: the ends then overlap and only two whales remain. Only 60 of the 212 range clicks belong to codas with no other coda over them. Of those, 28, 72 and 70% are in the middle.
- **Blurred clicks.** In FORK, 90% of the clicks in the middle lie further from both end sounds than most end clicks do. They are not a mix of the two ends. In ATWOOD and PINCHY it is 0 and 14%.
- **Second program.** Written separately with pandas. It returns K = 0.938 and all slopes to four decimals. By other methods, the range clicks fit the local mean better than a mix of the two ends (1.4 log units a click, 0.6 to 2.2, driven by FORK and PINCHY), and the mean slope is +0.056 (+0.027 to +0.086).

## Are there two kinds after all?

Perhaps. From 5 to 20 m both classes occur. On an axis taken from other whales, 10 to 17% of clicks lie midway between the mean `i` and the mean `a` of the tag. In PINCHY and on FORK's second day there is a dip between two groups. This was seen after the score, and the scale uses the labels it would test. It fits a picture of two kinds of click, one of which drifts with depth. That needs its own test.

## What it does not show

- **It names no cause.** Depth, time in the dive and state change together. Pressure on an air sac is one reading. If the sac kept its shape and only its volume followed pressure, frequency would grow with the cube root of pressure, a slope of about 0.33. That is our own rough estimate. We see a fifth of it or less.
- **It does not show that whales control the sound, or that they do not.** It says nothing about meaning or a listener.
- The tag sits on the caller. A distant whale may hear something else.
- Nine whales off Dominica, one team's spectra and labels, and recordings already used for other questions.

**Why it matters here.** Pages that compare `a` codas across depths, or forecast a spectral peak, should hold depth fixed. A change in the sound of `a` can be a change in depth.

## What would decide it

For jump or slide: clicks of both classes at one steady depth, on new tags, with an axis fixed on other whales. For the rise: tags with `a` codas of one type from the surface to 200 m in the same dive.

## Rules settled on the way

- The first plan says that checks 5 and 6 use "only" some codas. The program rebuilt the ends from them too, which left too few clicks for two of the three. We added the shares with the planned ends kept.
- In check 6 depth 60 s earlier replaces depth everywhere, ends included. Hardly any click then lies in the middle, and K says nothing.
- The four extra tags of check 8 went into the follow-up instead (all but sw103a, which has no labels).

## How this came about

The questions and the first test were designed by a separate agent (Claude Fable 5.2), the follow-up by the agent that ran both. The same agent wrote both programs, so this is not an outside review.
