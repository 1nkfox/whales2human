# T-392 · Implementation decisions

[First plan](plan.md) · [PR](https://github.com/DenisSergeevitch/whales2human/pull/392)

## After the notebook replay, before forecasting

I recovered 93/150 vs 1524/2985. I know that 61/150 flags lack even
one same-role, one-shorter start in the preceding ten seconds and that
two first changes on other roles have already begun by the last click.
[#115](https://github.com/DenisSergeevitch/whales2human/pull/115) also
reported the 48 first changes on the same role. [#134](https://github.com/DenisSergeevitch/whales2human/pull/134)
checked another set of timing cases. No outcome of the new forecast
was used to choose these details.

* Order marks within REC. Before A use 10 s of annotated history,
  including any role. A previous prompt return means a B start in
  [previous A, previous A + 2 s). The target is a **new** B start
  before A + 2 s versus at or after 2 through 10 s, conditional on
  a mark. Never substitute another B for an excluded one. A new
  start by A or B during the wait, including simultaneous starts,
  voids the decision. Include the nth mark by 1.35 s, count any
  further A mark through the deadline. Reject a cue if any mark of
  another series is within 2 ms of any of its observed clicks. Lock
  once eligible, ending on the return or timeout even if the outcome
  is later withheld for doubtful credit.
* Use ticks of 0.1 microsecond for arithmetic, rounding S19A.
  [T-37](../entry_motion.py) views, [T02](../recipient_pace.py)
  release buffers. Trailing half-second medians at 1 and 6 s before
  A onset, using the file rate. Take pressure depth and pitch at the
  later window and their differences. Use the log RMS of successive
  3-axis acceleration changes over those five seconds. Also use B
  count, time since latest B start, last B interval (10 s for
  missing), indicator of only one B, and previous prompt status.
  Add other-role count, count by A, age and click count of the
  reference, first and last gap through n, span to n and its
  difference from the previous span. The B benchmark knows status
  and time left as well, so it has the same exposure window.
* One unweighted fit per training fold, zero out constant columns.
  Give each scored date equal weight. Loss is conditional on a
  marked return. Count both signs and report all decisions. Hold
  predictions fixed for 10,000 whole-date bootstrap draws and cue
  rotations in time order including zero, independent by REC and A
  role. Check the derivative of mean saving at weight zero. Use
  refits for dropping a development date. No selection on later data.
* Check stricter eligibility without changing the model. Require
  a marked B return between the reference and the current A, check
  role and click agreement in S19A, and check a gap of ≥100 ms
  from decision to return. Separately count B starts before the nth
  mark and during the 400 ms wait. Quantify if B's prior coda
  continued through decision. Recheck the label audit allowing
  references to any role or using a gap between codas instead of
  onset distance. Show what survives in the single selected marks
  per date. These are sensitivity analyses.

## Preflight, before any forecast scores

The first run stopped on S19A row 110. Its tenth reported gap was
nonpositive. A second check assuming enough columns stopped at ICI41.
The complete screen found 14 rows with a nonpositive or unavailable
gap and 157 on 133b without a focal flag. All are in the alternative
annotation used for a sensitivity check. None is on 103a. Treat them
as unable to corroborate a source. Keep a hard error in the forecasting
inputs and leave S01 selection and all scoring rules unchanged.
