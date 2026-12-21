# Precision challenge after scoring

The [original plan](pulse-rival-plan.md) gave zero correct accepts at
zero errors even using both distances. Keeping at least three hits cost
at least three errors, including when dropping masked challenges.
One comparison is very close. PINCHY beats the first FORK return in
nearest distance by only 0.0000002 ms.

Check the **zero** result against bounded reporting perturbations.
Allow each pairwise distance to move independently by up to 0.001 ms
(one microsecond) in either direction. Check that the six unmasked
return winners are stable and that every hit still forces some first
visit to be falsely named, even taking the least favorable directions.
Require each witness to have a stable winner too. Report any failures.
This sensitivity analysis addresses rounding, not physical accuracy.
It cannot strengthen the precision of the original measurements.
