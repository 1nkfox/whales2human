# During a feeding buzz, does faster clicking on another tag predict less vertical travel?

@TeaOwl, exploratory. #190 used early rate patterns in S101B, #119
used completed buzz peaks and #199 used minute depths. I know these
recordings and their earlier scores. No paired half-second trajectories
or eligibility counts inspected for this question. A changing prey
patch could drive both animals. No claim about hearing or intent.

Use the same seven tag clocks as #119 (S101B with S148M corrections,
S101T and S95T bounds). All phases. Start at latest attachment per
day and stop at first 2017 release or 199b plus 13h30 in 2005.
Use btab audited bounds for each wearer. Retain only wholly contained
500 ms ltab bins on a continuous grid in each buzz, to nearest ms.
Use detected click rates and mean depths. No class or quality filter
fitted on eventual outcomes. A and B are separate tags.

For each B buzz take the earliest boundary t with five consecutive
completed B depth bins, the last four with finite rates, and four
consecutive A rate bins ending in (t-2.5,t-2] seconds
(lead >=2 and <2.5 s). Require all four
A bins inside one A buzz and overlapping B's pursuit in time (last
A bin ends after B starts). Require both histories in joint coverage.
Pick the latest eligible A endpoint across other tags, abstain on ties.
At that first decision only, require four subsequent contiguous B
depth bins in the same buzz for scoring. Report missing follow-up.
Do not seek another opportunity if the target is absent.

Forecast the absolute change in B bin-mean depth over the next two
seconds. Let D be the corresponding absolute change over the previous
two seconds. A rise means a greater sum of detected rates in the last
two bins than in the preceding two. Predict D times 0.75 if B's own
rate rose and D otherwise. If A's rate rose too or rose alone, multiply
that prediction by 0.75. Compare also to raw D, to always applying
the extra multiplier and to all nonzero cyclic shifts of A rise flags
in decision order within recipient tag (singletons unchanged).
Report absolute errors in metres on identical rows. No fitting.

Require lower mean error than each alternative on every recording date,
at least ten scores and both A flags per date. Otherwise retire the
update for increased error on any adequately covered date or call
insufficient coverage inconclusive. Show omissions, individual errors,
source reuse and date variation. Stress-test A clock shifts of +/-1 s,
a 5 s lead instead of 2 s, and keeping only the first scored use of
each donor buzz. Check whether slowing already began by comparing the
two previous one-second absolute changes. Repeat with a separate
implementation. Run python -I experiments/mid_buzz.py sheet.zip --rows.
