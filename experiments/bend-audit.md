# T-39 implementation notes before scoring

The [plan](bend-plan.md) stands. The source schema needs a few conventions.
Before scoring I saw that one development annotation had 54 clicks but
only 40 gap columns exist, and some rows have zeros or microsecond gaps.
Use the known time sequence up to the first missing or nonpositive gap
for competing marks. A bad tail cannot erase a usable prefix. No future
length, overlap flag or class enters a forecast. Count other starts in
[onset − 10 s, onset), isolation in [onset − 1 s, t]. Apply the five-second
exclusion through the endpoint after coverage checks. Use population
standard deviations, raw pressure difference divided by five for speed
and the 5 s angle ending at t for the quiet check.

I also saw discrepancies with the [S01](../SOURCES.md#s01-dominica-dialogues)
development annotations when comparing on tag and onset. As a sensitivity
check report development error on the original predictions where exactly
one S01 mark at the same onset agrees on role and the first three gaps
(within 2 ms), with no same-day S01 match to those gaps on another tag.
S01 shares underlying records, so agreement cannot validate an identity.
No change to the primary rule or decision thresholds. Insufficient coverage
(fewer than four development dates or ten transfer events) takes precedence
over a negative verdict.
