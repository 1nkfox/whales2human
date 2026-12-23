# Secondary local replay on the original 18 BLE pilot dates

Known before replay: only 4 pilot dates qualified on the first
hydrophone pair. #2187's other 53 dates gave five qualifying days
and a 9.964 point gain over level. Keep both analyses separate.
The pilot cannot meet the original five-date requirement. No new
recordings, selection changes, threshold updates or pooling.

Apply #2187 at 464c799e196837d5ec972d81749aa0a92401fe0e unchanged
to all 18 stored prefixes under ../inputs/holdchannel. Keep the
original decoding exclusion and exact channels 1/2 peak, correlation,
lag and bin criteria. Use the same one choice per date and the
same early and late halves, held pair lag and level medians, nearest
early time, 29 quarter-second shifts, balanced recalls and date
omissions. There are no July 3 or 4 dates in this pilot.

Two descriptive checks, neither affects eligibility. First, using
early channel 3/4 lags only, flag a date as stable and separated if
each group's most common integer lag has >=75% support and the group
medians differ by >=1 sample. Report group sizes, medians, modal
fractions and late balanced delay per date without a tuned cutoff.
Second, test every pair of raw channels on each qualifying 15 s excerpt
for exact equality or absolute zero-lag Pearson correlation >=.99.
Report maximum absolute correlation. Such flags could arise from
shared input or electronics. Their absence cannot establish independent
sources. This local review only tests signal consistency.
