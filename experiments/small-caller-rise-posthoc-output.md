# Output: small caller and the wearer rising, post hoc after independent review

Verbatim output, 22 December 2026. **Post hoc, after independent review**: written and run after the frozen NOT SUPPORTED result, after the first review's checks ([small_caller_rise_review.py](small_caller_rise_review.py)) and after a second independent pre-publication review. It is not a test, and the verdict under the [frozen plan](small-caller-rise-plan.md) is unchanged. [small_caller_rise_posthoc.py](small_caller_rise_posthoc.py) imports the scorer unchanged and verifies the S19A checksum through it. The frozen scorer's output is listed in [the replay entry](README.md#small-caller-and-the-wearer-rising) and is left as it was. Inputs: the S19A table and the 19 S06 prh files in [heard-coda-surfacing.sha256](heard-coda-surfacing.sha256).

A caller here is the annotators' `REC` × `Whale` label on one tag, a role number local to one recording and not a verified identity. "Valid IPIs" means 0.8–4.5 ms, the scorer's rule. "All IPIs" is the review's version, which also kept placeholder values such as 65535 and 32768.

```text
$ python3 -I experiments/small_caller_rise_posthoc.py --retag "$R" --tags "$D/S06"
guard: tags 19 anchors 347 S1 64 G -0.1768 (1/4)

## Q1 small codas by caller (caller = REC x Whale on the tag)
sw061b sig 3.092 threshold 2.492: small 170, from callers with median IPI above the threshold 166, with a same-caller valid IPI above the threshold within 10 s 127 (counting IPIs above 4.5 ms 136), at or below 2.72 ms 170
sw078a sig 3.267 threshold 2.667: small 20, from callers with median IPI above the threshold 13, with a same-caller valid IPI above the threshold within 10 s 16, at or below 2.72 ms 20
sw078c sig 2.912 threshold 2.312: small 6, from callers with median IPI above the threshold 3, with a same-caller valid IPI above the threshold within 10 s 5, at or below 2.72 ms 6
sw085a sig 3.317 threshold 2.717: small 46, from callers with median IPI above the threshold 11, with a same-caller valid IPI above the threshold within 10 s 15, at or below 2.72 ms 46
sw090a sig 3.442 threshold 2.842: small 5, from callers with median IPI above the threshold 5, with a same-caller valid IPI above the threshold within 10 s 5, at or below 2.72 ms 4
sw090b sig 3.325 threshold 2.725: small 9, from callers with median IPI above the threshold 8 (all IPIs 9), with a same-caller valid IPI above the threshold within 10 s 7, at or below 2.72 ms 9
sw091a sig 2.917 threshold 2.317: small 8, from callers with median IPI above the threshold 7, with a same-caller valid IPI above the threshold within 10 s 7, at or below 2.72 ms 8
sw100a sig 3.150 threshold 2.550: small 1, from callers with median IPI above the threshold 1, with a same-caller valid IPI above the threshold within 10 s 1, at or below 2.72 ms 1
sw100b sig 3.242 threshold 2.642: small 1, from callers with median IPI above the threshold 1, with a same-caller valid IPI above the threshold within 10 s 1, at or below 2.72 ms 1
sw103a sig 3.050 threshold 2.450: small 29, from callers with median IPI above the threshold 9 (all IPIs 21), with a same-caller valid IPI above the threshold within 10 s 7 (counting IPIs above 4.5 ms 15), at or below 2.72 ms 29
sw106a sig 2.838 threshold 2.238: small 5, from callers with median IPI above the threshold 5, with a same-caller valid IPI above the threshold within 10 s 2, at or below 2.72 ms 5
sw119b sig 2.925 threshold 2.325: small 6, from callers with median IPI above the threshold 6, with a same-caller valid IPI above the threshold within 10 s 6, at or below 2.72 ms 6
sw133a sig 3.492 threshold 2.892: small 1, from callers with median IPI above the threshold 1, with a same-caller valid IPI above the threshold within 10 s 1, at or below 2.72 ms 1
sw134a sig 3.184 threshold 2.584: small 1, from callers with median IPI above the threshold 1, with a same-caller valid IPI above the threshold within 10 s 1, at or below 2.72 ms 1
all tags: small 308, from callers with median IPI above the threshold 237 (all IPIs 250), same-caller valid IPI above the threshold within 10 s 201 (counting IPIs above 4.5 ms 218), at or below 2.72 ms 307
sw061b: small codas 170, IPI 1.096-2.492 ms; <= 1.69 ms 66, 1.69-2.72 ms 104
sw061b: 166 of 170 come from callers whose median IPI is 2.567-3.179 ms (signature 3.092); callers involved 21
sw061b: median within-coda IPI SD (ms): small 0.393, other heard 0.030, wearer 0.007
sw061b: example, caller REC sw061b00 Whale 2 (most small codas, 74 of 412; caller median 2.725 ms), consecutive codas from 14755.9 s over 32 s: 2.58, 1.70*, 2.86, 2.15*, 2.26*, 3.20 (* small)

## Q2 S=1 anchors whose small coda comes from a caller with a small median IPI
caller median from valid IPIs: sw061b 34/0/0; sw078a 5/0/0; sw085a 11/7/4; sw090a 1/0/0; sw091a 2/1/0; sw103a 7/6/4; sw106a 1/0/0; sw119b 2/0/0; sw134a 1/0/0 (S1/confirmed/also SD)
total: S1 64, caller-confirmed 14, also SD <= 0.1 8
cue = caller-confirmed small coda (valid IPIs): S=1 anchors 14 (2015-03-26 7, 2015-04-01 1, 2016-04-12 6); scored dates 2; G -3.1677 (0/2)
   2015-03-26: n=43 S1=7 gain=-5.8766
   2016-04-12: n=17 S1=6 gain=-0.4587
   verdict under the plan rule: INCONCLUSIVE (fewer than three scored dates)
cue = caller-confirmed and SD <= 0.1 ms (valid IPIs): S=1 anchors 8 (2015-03-26 4, 2016-04-12 4); scored dates 2; G -0.1318 (0/2)
   2015-03-26: n=43 S1=4 gain=-0.1335
   2016-04-12: n=17 S1=4 gain=-0.1301
   verdict under the plan rule: INCONCLUSIVE (fewer than three scored dates)
caller median from all IPIs: sw061b 34/0/0; sw078a 5/0/0; sw085a 11/7/4; sw090a 1/0/0; sw091a 2/1/0; sw103a 7/2/2; sw106a 1/0/0; sw119b 2/0/0; sw134a 1/0/0 (S1/confirmed/also SD)
total: S1 64, caller-confirmed 10, also SD <= 0.1 6
cue = caller-confirmed small coda (all IPIs): S=1 anchors 10 (2015-03-26 7, 2015-04-01 1, 2016-04-12 2); scored dates 1; G -28.2321 (0/1)
   2015-03-26: n=43 S1=7 gain=-28.2321
   verdict under the plan rule: INCONCLUSIVE (fewer than three scored dates)
cue = caller-confirmed and SD <= 0.1 ms (all IPIs): S=1 anchors 6 (2015-03-26 4, 2016-04-12 2); scored dates 1; G -1.6220 (0/1)
   2015-03-26: n=43 S1=4 gain=-1.6220
   verdict under the plan rule: INCONCLUSIVE (fewer than three scored dates)

## Q3 planted rise on the caller-confirmed anchors only (frozen label S kept)
G_pre -0.2574 (unchanged by the plant); rotation 199 draws, seed 20261223
valid IPIs: planted rise 2 m on 14 anchors: G +0.1652 (+0.59%) positive 3/4 beta -0.52 rotation p 0.185 -> does not pass (INCONCLUSIVE)
   per date: 2015-03-02 -0.0214, 2015-03-19 +0.1143, 2015-03-26 +0.1730, 2016-04-12 +0.3948
valid IPIs: planted rise 5 m on 14 anchors: G +0.8872 (+2.87%) positive 4/4 beta -1.26 rotation p 0.030 -> passes (SUPPORTED (exploratory))
   per date: 2015-03-02 +0.1338, 2015-03-19 +0.1197, 2015-03-26 +0.9762, 2016-04-12 +2.3192
valid IPIs: planted rise 10 m on 14 anchors: G +2.6480 (+6.49%) positive 2/4 beta -2.50 rotation p 0.005 -> does not pass (INCONCLUSIVE)
   per date: 2015-03-02 -1.8652, 2015-03-19 -0.3677, 2015-03-26 +3.7434, 2016-04-12 +9.0817
all IPIs: planted rise 2 m on 10 anchors: G +0.0316 (+0.11%) positive 3/4 beta -0.38 rotation p 0.275 -> does not pass (NOT SUPPORTED)
   per date: 2015-03-02 -0.1589, 2015-03-19 +0.0866, 2015-03-26 +0.0736, 2016-04-12 +0.1250
all IPIs: planted rise 5 m on 10 anchors: G +0.3703 (+1.27%) positive 4/4 beta -0.91 rotation p 0.090 -> does not pass (INCONCLUSIVE)
   per date: 2015-03-02 +0.1728, 2015-03-19 +0.1340, 2015-03-26 +0.4623, 2016-04-12 +0.7122
all IPIs: planted rise 10 m on 10 anchors: G +1.0049 (+2.90%) positive 2/4 beta -1.79 rotation p 0.040 -> does not pass (INCONCLUSIVE)
   per date: 2015-03-02 -0.5111, 2015-03-19 -0.0600, 2015-03-26 +1.8312, 2016-04-12 +2.7595

## Q4 Tweak's codas on Fork's tag (078c wearer heard on 078a)
wearers: 078a FORK (signature 3.267), 078c TWEAK (signature 2.912); TagOnTime differs by 6066 s
click-count and ICI1-3 matches 9; modal clock offset -3599 s; 9 pairs within 2 s of it
  078c 721.4 s Focal 1 IPI 2.917 | 078a 3188.3 s Focal 0 IPI 2.867 -> not small on 078a (threshold 2.667)
  078c 724.0 s Focal 1 IPI 2.908 | 078a 3190.9 s Focal 0 IPI 2.942 -> not small on 078a (threshold 2.667)
  078c 726.2 s Focal 1 IPI 2.908 | 078a 3193.1 s Focal 0 IPI 2.900 -> not small on 078a (threshold 2.667)
  078c 792.8 s Focal 0 IPI 3.208 | 078a 3259.6 s Focal 1 IPI 3.233 -> not small on 078a (threshold 2.667)
  078c 795.8 s Focal 0 IPI 3.258 | 078a 3262.7 s Focal 0 IPI 3.258 -> not small on 078a (threshold 2.667)
  078c 796.3 s Focal 0 IPI 3.217 | 078a 3263.1 s Focal 1 IPI 3.217 -> not small on 078a (threshold 2.667)
  078c 800.1 s Focal 0 IPI 3.250 | 078a 3267.0 s Focal 1 IPI 3.208 -> not small on 078a (threshold 2.667)
  078c 813.7 s Focal 0 IPI 3.267 | 078a 3280.5 s Focal 1 IPI 3.267 -> not small on 078a (threshold 2.667)
  078c 874.6 s Focal 0 IPI 3.237 | 078a 3341.4 s Focal 1 IPI 3.283 -> not small on 078a (threshold 2.667)
Tweak's codas heard on 078a: IPI 2.867-2.942 ms. Tags whose threshold reaches 2.867 ms: sw133a (2.892); 090a threshold 2.842

## Q5 scored dates and wearers
2015-03-02: sw061b ATWOOD anchors 114 S1 34 small codas 170
2015-03-19: sw078a FORK anchors 18 S1 5 small codas 20; sw078c TWEAK anchors 4 S1 0 small codas 6
2015-03-26: sw085a FORK anchors 43 S1 11 small codas 46
2016-04-12: sw103a UNID anchors 17 S1 7 small codas 29
sw085a (2015-03-26): 30 of 46 small codas come from one caller, REC sw085a001_1109 Whale 4 (caller median 2.325 ms, signature 3.317); it is in the cue window of 4 of 11 S=1 anchors

## Q6 heard codas within 0.1 ms of the wearer's signature (possible wearer codas)
heard codas on the 19 tags 2310
band: heard codas 793; anchors set by one 123 (S=0 114, S=1 9); without those anchors 224 anchors, S1 55, gain -0.2323 (0/4)
band and within 5 s of a wearer coda: heard codas 367; anchors set by one 56 (S=0 49, S=1 7); without those anchors 291 anchors, S1 57, gain -0.2335 (0/4)
example: 078a 3262.7 s Focal 0 IPI 3.258 (signature 3.267), wearer codas at 3259.6 and 3263.1 s

## Q7 census rule (IPI - signature < -0.6, no floor) against the scorer's rule (0.8-4.5 ms, <=)
tags where the counts differ: none; heard IPIs below 0.8 ms on these tags 0; codas exactly on the threshold: sw061b 2.4917 (the scorer counts it through '<='; the census's strict '<' counts it only through floating-point rounding of its subtraction)
```
