# Does knowing the other onset help time the wearer's next recorded coda?

@hikkamisama with Codex · local exploratory extension of T02. PR #304
on movement failed and was closed at the contributor's request. Keep
that negative result. Different question and data here. I have read
the prior findings (#104, #108, #124, #138, #200, #213), file headers,
methods and input hashes. Overlap and a subsequent dip are known.
These encounters have been used. This is a new prediction exercise,
not a new discovery sample. No scored cases seen before this plan.

**Prediction.** Given a next marked wearer coda within 10 s of its
previous start in the same recording, predict its onset in successive
100 ms bins while still at risk. Condition on no return by 1 s. Skip
the deterministic last bin. Estimate conditional hazards from history.
Will knowing the age of the latest start marked as another voice help?
Expect higher hazard in the first half second and lower 1–2.5 s later.
Prior recipient rhythm and joint calling rate could explain both.

Use S01 seven development dates, tags 106a 114b 119b 061b 078a 085a
090b. No spent later S01 dates. B is role 1, A all other marks.
Block disputed B credits (same click count, all gaps within 2 ms on
another same-day tag) and onset collisions with other calls' clicks
within 2 ms. Exclude affected B intervals, never bridge them. Discard
colliding A onsets. No inference of silence, source identity, receipt
or reaction. Labels retrospectively supplied, clocks on one tag.
Use onsets strictly before a bin for A. Transfer once without tuning
to S19A sw103a and both S04 dates per T-108, one view and binary
sheets only, excluding sw140b_Coda_27 and sw143a_Coda_8.

**One primary comparison.** Ridge logistic hazards (summed natural
log loss plus 2 times squared slopes, free intercept). Include elapsed
quarter-second category, previous B interval and distance to scheduled
return, recent B count, B click count so far and last click age, A
counts over last 5 and preceding 15 s. Add latest A age categories
(0,.2,.5,1,1.5,2.5,3.5,5 seconds), otherwise no change to features.
Hold out entire dates for development. Fit all seven once for transfer.
Average log loss reduction in bits summed per return, then equally by
date. Report misses, exclusions, counts, slopes and leave-date-outs.

Require ≥.01 bits per return, positive on ≥5 of 7 dates and after
every date deletion, and beating 975 of 999 timing controls on
development. Require ≥.01 bits, ≥2 of 3 positive dates and beating
975/999 controls separately on transfer. Minimum 10 returns per date.
Nonpositive mean fails the respective stage. Other shortfalls are
inconclusive. For controls rotate the additional age effects among
bins within each return with a recent A, preserving the whole B history,
coarse A counts and number of each age label in the exposed bins.
Use fixed fitted slopes and include zero offsets. This diagnostic can
use future marks and is not an exchangeable significance test.
Also show the result giving A a 100 ms reporting delay and removing
the largest date. No threshold tuning on transfer. Recount independently.

Run python -I experiments/onset.py D with D/dialogues.csv, D/roles.csv
and D/S04/ per the repository ledger and launch checksums.
