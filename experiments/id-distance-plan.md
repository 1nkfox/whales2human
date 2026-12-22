# Does a close delay profile on two dates screen out missing names?

@alitsvin with Codex. Exploratory reuse of [#1407](https://github.com/alitsvin/whales2human/blob/64ce6ea30537d72dd0355a13a14c43d3ef1f2895/experiments/id-unknown.md).
I have seen #1399 and #1407 results. Relative confidence named 39/190
outsiders. Absolute resemblance across days may reject these mistakes.
Similar pulse spacing across whales or recording channels could defeat it.
The target at clip end is S01 catalogue IDN on S07 mono clips. Pulse
spacing helped assign labels. No independently localized caller, listener,
behavior or response horizon is available.

Replay the pinned #1407 script unchanged. Stop if forced intact hits
differ from 142/190 or missing-gallery trials differ from 190 outsiders
and 393 repeated known controls. Hold out each whole 2005 date (Jan 23,
26 and Feb 3, 7, 17, 18), keeping shared views together. Train on the
other dates including Feb 1, 2 and Mar 2. Remove each scored ID present
on the test date in turn from all training, including calibration.
Keep #1407 predictions including possible 5130. Exclude unknown labels
as before. Compare forced names and the original 0.90 rule.

Replace the confidence gate only. For each candidate ID take the maximum
cosine similarity of the raw 30-bin #1399 delay profile to that ID on
each training date, then the second highest date maximum. Require two
dates with nonzero profiles. Abstain for missing support or zero query.
For each training clip exclude its entire date and own ID from references.
Record the highest supported rival score across IDs. Use the nearest-rank
90th percentile of these finite scores in this training fold as cutoff,
abstaining throughout if none exist. Issue the predicted ID only when its
score strictly exceeds that cutoff. This guards against a close rival
even when the classifier would have picked a different name.

Require fewer false outsider names than #1407 and at most 10% of all
outsiders named, at least 90% correct among known names issued and at
least 25% of known trials correctly named. Require all four pooled and
after dropping each date's scores. Undefined precision fails. Report
daily and by omitted ID, including wrong names, missed known trials,
unsupported predictions and abstentions. Compare errors rescued and
introduced versus #1407. Repeated controls share clips. As a diagnostic
repeat the gate with #1399's 30 ms earlier profiles and their own training
cutoffs, holding predictions fixed. Comparable performance would weaken
a pulse-specific interpretation. Seek independently localized unfamiliar
whales on new receivers before claiming source identification.
