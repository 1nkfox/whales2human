# Next buzz: frozen held-out output and post hoc checks

Plan [next-buzz-plan.md](next-buzz-plan.md) (commit `0a0224738`), development
output and frozen cue [next-buzz-dev.md](next-buzz-dev.md) (commit
`3b0956fce`). The test below was run once, after both commits.

## Frozen test on CETI 2024

`python3 -I experiments/next_buzz.py DIR test` printed:

```
DSWP 2014-18 (development): listed buzzes 3686
  excluded, no next listed buzz in the same dive: 272
  excluded, gap in order before the buzz: 160
  excluded, missing depth or vertical speed: 0
  excluded, missing cue: 1
  excluded, missing elapsed or previous wait: 0
  scored 3253 buzz ends, 239 dives, 20 tags/whales
CETI 2024 (held out): listed buzzes 336
  excluded, no next listed buzz in the same dive: 24
  excluded, gap in order before the buzz: 0
  excluded, missing depth or vertical speed: 100
  excluded, missing cue: 0
  excluded, missing elapsed or previous wait: 0
  scored 212 buzz ends, 18 dives, 9 tags/whales
frozen primary cue rate; coefficient -0.1005 per DSWP SD
       n  msle_R  msle_cue   mae_R_s  mae_cue_s    gain
unit                                                   
U001  14  0.5704    0.5298   59.0058    58.6999  0.0406
U004  24  0.4327    0.4182   52.3997    52.6861  0.0145
U005  11  0.3073    0.2943   54.5947    53.3055  0.0130
U008  26  0.2909    0.2743   42.8272    42.4509  0.0166
U009   9  0.7039    0.6664  115.9306   112.2756  0.0375
U010  50  0.5924    0.5768   65.1658    66.8144  0.0156
U011  62  0.6072    0.5777   77.2998    74.5147  0.0295
U012   9  1.7334    1.6081  125.6472   119.6112  0.1253
U013   7  0.1661    0.1118   37.4459    33.8799  0.0543
CETI 2024: tags 9, buzz ends 212
  MSLE R 0.600472  R+rate 0.561932  gain +0.038540
  MAE R 70.035 s  R+rate 68.249 s
  tag bootstrap 95% CI +0.020901 to +0.063400; positive tags 9/9
  within-tag permutation p = 0.0010
  event-weighted gain +0.028043
  drop-one-tag gain range +0.027691 to +0.041731
VERDICT: held
```

All four pre-declared conditions pass: gain > 0, bootstrap lower bound
> 0, 9/9 tags positive (≥ 60% needed), permutation p = 0.001 (the smallest
value 1,000 permutations can give). MSLE falls by 6.4%. Mean absolute error
falls from 70.0 to 68.2 s; it rises on two tags (U004, U010) even though
their log error falls.

## Post hoc checks (added after the verdict, not part of it)

`python3 -I experiments/next_buzz.py DIR posthoc` printed (the two
eligibility blocks repeat the counts above and are omitted here):

```
POST HOC (not part of the frozen verdict)
  1. within-dive permutation p = 0.0010
  2. CETI leave-one-tag-out refit of both models: tags 9, n 212, MSLE R 0.620225, gain +0.055483 [+0.002128, +0.113092], positive 8/9
  3. wait minus post-buzz pause, refit on DSWP: tags 9, n 212, MSLE R 0.644157, gain +0.037876 [+0.020509, +0.062519], positive 9/9
  4. original wait, rival + log pause (needs the pause to end): tags 9, n 212, MSLE R 0.575618, gain +0.029873 [+0.014712, +0.051277], positive 9/9
  5. rival + 3-D speed, log duration, log ramp: tags 9, n 212, MSLE R 0.592125, gain +0.037126 [+0.023382, +0.055524], positive 9/9
  6. acoustic-only rival, all rows with a next buzz: tags 12, n 312, MSLE R 0.583502, gain +0.021840 [-0.004421, +0.054994], positive 9/12
  6b. same, only rows without movement data: tags 3, n 100, MSLE R 0.573548, gain -0.024301 [-0.047397, +0.001922], positive 1/3
  7a. first buzz of dive: tags 9, n 18, MSLE R 0.663788, gain +0.025842 [-0.025381, +0.080690], positive 5/9
  7b. order >= 2: tags 9, n 194, MSLE R 0.595148, gain +0.039231 [+0.020422, +0.066578], positive 9/9
  8. per-tag slope of rival residual on rate (log s per Hz): negative 8/9, median -0.0252
  9. median rate DSWP 54.42 Hz, CETI 54.29 Hz; mean rival residual on CETI -0.0311
```

What they show:

1. Shuffling the cue among buzzes of the same dive never matched the real
   gain, so the dive's average click rate (dive phase, patch) does not
   carry it.
2. Refitting both models on CETI alone (leave one tag out) keeps the gain,
   so it is not a correction of DSWP-to-CETI miscalibration.
3. **Not just the pause.** [T-590](../theories/current/tempo-pause.md)
   showed faster clicks precede a slightly shorter pause to the next
   echolocation train. Removing that pause from the wait leaves the gain
   unchanged (+0.0379, 9/9). Adding the pause to the rival (not available
   at the last click) still leaves +0.0299, 9/9.
4. Adding 3-D speed (tactic axis of Zaffina et al.), duration and ramp-up
   to the rival leaves +0.0371, 9/9.
5. **Counterexample.** The three CETI tags without movement data (100 buzz
   ends, excluded from the frozen test because the rival needs depth) go
   the other way under an acoustic-only rival: 1 of 3 tags, −0.0243. With
   them included the acoustic-only gain is +0.0218 with an interval that
   includes zero (9/12 tags). Why these tags differ is unknown.
6. The cue's distribution is the same in both collections (median 54.4 vs
   54.3 Hz).
