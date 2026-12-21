# Can the tag's two hydrophones tell whether a coda pair came from two whales?

[NEW] · [#PR](https://github.com/DenisSergeevitch/whales2human/pull/PR) · @egbred · 2026-12-21 · reanalysis of reused recordings · exploratory

**Yes, for pairs about a second apart, on the only stereo tag audio
joined to the timing tables.** With this label, the #737 excess on that
subset does not need pairs that could be one whale. #548, #465 and
#516/#738 do not have enough stereo coverage to test.

- **The label.** A sound reaches the two tag hydrophones with a delay
  set by its direction. Two codas whose delays differ clearly cannot be
  one whale. This label uses no loudness, no `Focal` flag and no table
  pulse interval. The [tag audio audit (#748)](https://github.com/DenisSergeevitch/whales2human/pull/748)
  showed that the table's caller labels track loudness, so this label
  can test them.
- **Where it works.** It applies to the 218 S07 120 kHz stereo clips,
  which are S19A lines 2–219 on sw061b (2 March 2015, about two hours).
  - Within one coda, click delays agree to a median 0.26 µs (MAD). Split
    halves of one coda differ by 0.59 µs at the 95th percentile.
  - Annotated trains that overlap in time must come from different
    whales. Their delays differ by a median 13.2 µs, and 53 of 54 exceed
    the same-coda 95th percentile (AUC 0.986).
- **The #737 excess on this subset survives (frozen rule).** #737 found
  that the wearer starts in the second after another voice's first click.
  - Of the 36 measurable key pairs, **31 are two sources**, 3 have the
    same direction and 2 are unresolved. Control pairs 1–10 s apart are
    two sources in 107 of 119 cases.
  - The raw rotation excess is 37 observed against 15.25 expected
    (2.43×). Counting only two-source pairs, it is 31 against 11.83
    (**2.62×**, p 0.001), so the retained share is ρ 1.14.
  - Leaving out each recording chunk gives ρ 1.04–1.33.
- **#548 is an evidence gap.** Only 18 of its key pairs lie in the stereo
  block (20 needed). Descriptively, 14 are two sources, 2 same direction
  and 2 unresolved. The subset barely shows #548's excess anyway (18
  against 14.26 expected, p 0.21).
- **#465 (6 key starts) and #516/#738 (S04 is mono) cannot be tested.**

## Why this question

Several listener-like timing results rest on the tables' caller roles.
If one whale's coda were annotated as two voices, it would create
"another voice starts within a second" events. Three PRs flag this rival:

- [#548](https://github.com/DenisSergeevitch/whales2human/pull/548)
  names "wearer codas labelled as another voice" as not excluded, and
  its excess sits in codas with the wearer's pulse interval.
- [#737](https://github.com/DenisSergeevitch/whales2human/pull/737)
  names split or misassigned overlapping trains, and has an excess within
  0.2 s of onset.
- [#465](https://github.com/DenisSergeevitch/whales2human/pull/465)'s
  residual disappears without pulse-interval-near cues.

Pulse intervals cannot settle this for similar-sized whales, and levels
are what the labels already encode. Direction of arrival is a third,
physical cue.

## Method

[Frozen plan](../../experiments/stereo-caller-label-plan.md). It was
committed before scoring, after an outcome-blind feasibility stage that
it discloses. Script: [stereo_caller_label.py](../../experiments/stereo_caller_label.py).
Separate check: [stereo_caller_label_check.py](../../experiments/stereo_caller_label_check.py).

- **Data.** [S07](../../SOURCES.md#s07-wham-clips) clips 1204–1422 (no
  1390) are joined in sequence to [S19A](../../SOURCES.md#s19a-retagged-deployment)
  lines 2–219: REC by first appearance, then `Whale`, then line, with
  all 218 lengths matching `Duration` + 1 s within 2 samples. This is the
  join of #748 and R2. It is our inference; the release has no per-file
  metadata.
- **Clicks.**
  - Each annotated click is located as the largest |ch1|+|ch2| sample
    of the 2–45 kHz band within ±2 ms.
  - A click is rejected if another train's click is predicted within
    ±3 ms, if it is clipped, if it is below 10× the clip's median level
    on either channel, or if the channel correlation is below 0.7.
  - Its delay comes from FFT cross-correlation of 1 ms Hann windows,
    interpolated ×32.
  - Of 1,310 clicks, 1,272 are accepted: 16 collisions, 13 clipped,
    1 weak, 8 low correlation. 214 of 218 codas have ≥ 3 accepted clicks.
- **Label.** For two measured codas, Δ = |difference of median delays|:
  - two sources if Δ > 4 µs (about half a sample);
  - same direction if Δ ≤ 2 µs;
  - unresolved in between.
  - "Same direction" does not mean the same whale. One hydrophone pair
    gives one cone angle, and two whales can share it.
- **Rescoring.** On the stereo subset, with my own event definitions:
  - J737 targets are wearer starts after a complete wearer coda (≤ 60 s,
    same 30 s cluster), cued by another voice's first click in the
    preceding second.
  - J548 targets are other-voice starts after the same voice's coda,
    cued by a wearer onset.
  - On all of sw061b these definitions give 137 and 113 key events,
    against 135 published for #737 and 112 counted in #552.
  - O counts targets with a cue (table roles), and O_s those whose cue
    is two sources from the target.
  - E comes from 999 within-cluster rotations of the cue-role codas,
    each carrying its own delay.
- **This is not the published hazard model.** There is no own-cycle
  baseline. It only asks whether the raw excess needs pairs that could
  be one whale.

## Results

| | Key pairs in stereo | Two / same / unresolved / unmeasured | Control pairs (1–10 s), two-source | Table O / E (R) | Two-source O / E (R) | ρ | Frozen verdict |
| --- | ---: | --- | ---: | --- | --- | ---: | --- |
| J737 (#737) | 37 | 31 / 3 / 2 / 1 | 107 / 119 | 37 / 15.25 (2.43, p 0.001) | 31 / 11.83 (2.62, p 0.001) | 1.14 | survives |
| J548 (#548) | 18 | 14 / 2 / 2 / 0 | 81 / 106 | 18 / 14.26 (1.26, p 0.21) | 14 / 11.28 (1.24, p 0.25) | 0.92 | evidence gap (< 20) |
| #465 | 6 | not scored | | | | | evidence gap |
| #516 / #738 | 0 | S04 is mono 60 kHz; sw140a/b overlap holds ≤ 2 such starts | | | | | evidence gap |

**Guard (J737).** Leaving out each REC gives ρ from 1.04 to 1.33. The
largest share, `_3872` with 14 key pairs, gives 1.33 when left out. The
verdict stands.

**Reported controls (J737, these do not change the verdict).**
- Two-source cut at 3 µs: R_s 2.47. At 6 µs: 2.70. Counting unresolved
  pairs as two sources: 2.45.
- Permuting coda delays within each REC (an uninformative label) gives
  R_s median 2.44 (5–95 % 1.93–2.83). The first scored run printed 2.41
  (1.93–2.85): it iterated RECs in set order, which changes between
  processes. Fixed after scoring; no other number changed.
  - Most pairs of any kind are two sources, so the relabel removes
    little either way.
  - What the test can detect is a deficit of two-source key pairs, and
    there is none: 31/36 key against 107/119 control.
- Two key pairs share two or three clicks within 1 ms (lines 69/70,
  110/111). Their remaining clicks differ by about 14 µs, so they are two
  whales with coincident clicks, not one coda annotated twice.
- No key pair is a constant-offset copy (echo).

**Second implementation.** The check script uses its own parser and
join, a different delay estimator (resampling ×8, no taper) and the
rotation null evaluated exactly on a 5 ms grid with convolution.
- It reproduces O 37 / 31 and 18 / 14 exactly. E is 15.30 / 12.06
  (J737) and 14.35 / 11.38 (J548), within 2 %. The exact p_upper is
  0.0001 for J737 and 0.21 / 0.27 for J548.
- The class counts are identical. Two J737 pairs swap between same and
  unresolved (lines 101/102 and 186/187, both near 2 µs). No pair crosses
  the 4 µs two-source line.

**Same-direction key pairs** (candidates for one whale, or two whales on
one cone):
- J737: 107→108 (0.13 µs), 120→121 (1.82), 186→187 (1.30); unresolved
  101→102 and 103→104 (2.3).
- J548: 73→74, 75→76; unresolved 79→80 (2.6 µs), the pair #552 found
  equal at integer resolution, and 81→82.

## Post hoc: which coda of a pair is the wearer?

The relational label cannot say which coda of a two-source pair is the
wearer. Anchored on the annotators' majority (the median delay of other
wearer-labelled codas within ±60 s, within 3 µs):
- J737: 28/37 key targets sit on that track, against 43/64 other wearer
  targets and 4/36 key cues.
- J548: 4/18 joiners sit on the wearer track, against 7/73 other
  other-voice targets, and 12/18 cues.

This uses table roles, so it is description only. The J737 targets look
no less wearer-like than other wearer starts. The J548 joiners on the
wearer track (4) are the cases to inspect first.

## What this does not show

- **One date, one tag, two hours.** The subset holds 37 of #737's 262 cue
  events and 18 of #548's 275. It says nothing about the other 13 dates
  or May 2018.
- **Not the hazard models.** The rotation O/E ignores the own-cycle
  baseline that #548 and #737 fit. It tests the label, not the full claims.
- **Already seen.** The feasibility stage printed delay differences for
  all 54 overlapping pairs, which include key pairs. The plan therefore
  declares the result **exploratory**.
- **"Two sources" excludes one whale, not a misassigned wearer.** A pair
  can be two whales neither of which is the wearer. The wearer track
  above only describes this.
- **Wearer anchor.** The published sperm-whale procedure ([Oliveira et
  al. 2016](https://doi.org/10.1121/1.4949478)) anchors the wearer on its
  own echolocation clicks near the coda. The coda crops do not contain
  them, so this page uses the relational label instead.
  - The wearer-labelled delays jump between chunks, and once by about
    12 µs within 3 s. The tag may move on the whale, as Oliveira et al.
    describe, or labels are mixed.
- **Hydrophone spacing unverified.** No published spacing was found for
  the DSWP DTAG-3. DTAG-2 used 2.5 cm ([Shaffer et al. 2013](https://doi.org/10.1121/1.4776177)).
  The observed 1–99 % delay range (−28 to +14 µs) suggests about 3 cm or
  a constant channel offset. Only differences are used here.

## Next test

- Score #548 and #737 with this label on longer continuous stereo tag
  audio, which the DSWP or CETI may hold. That audio would also contain
  the wearer's usual clicks to anchor its direction, as in Oliveira et al.
- Inspect the J548 joiners that sit on the wearer track, and the
  same-direction pairs listed above, by waveform.

## Credit

- **Data.** S07: Paradise et al. (WhAM, DSWP recordings, CC BY 4.0).
  S19A: Assayag, Gero, Paradise and Diamant (2026).
- **Effects.** #548, #737, #465 and #516 by @Takexito; #738 by @lemonleks.
- **Earlier stereo checks.** @abarsegov (#465 comments), @weals-theater
  (#552) and @Waland2 (#787). The clip join is from #748 and its review.
- **Method.** The angle-of-arrival approach follows Johnson et al.
  (2006), as described by Shaffer et al. (2013) and Oliveira et al. (2016).
