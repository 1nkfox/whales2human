# T-688 decisions

[Original plan, 86328d04](https://github.com/ormeilu/whales2human/commit/86328d0483cba7628bd97a57beed004a90fea4c7)
· [PR #688](https://github.com/DenisSergeevitch/whales2human/pull/688)

## Before scoring either panel

- Some S19A dates have two language formats. Group by the tag's three
  day digits, unique by date here. Compare the first min(nClicks − 1, 40)
  gap fields as printed for disputed credits. Keep the two opening fields
  as printed. Some rows have internal zeroes followed by positive entries
  beyond the nominal count, e.g. line 156. Sum all 40 slots for the
  competing-mark screen, treating blanks as zero. Include the first mark
  and every positive step. Compare times as decimals.
- Use all nondisputed starts in [onset − 10 s, onset) on this tag for
  activity history, even across excerpt boundaries. Use the same rule
  ending 6 s earlier in the backward check. Do not select or refit based
  on follow-up calls. Counts of each source per REC need not balance.
- All available dates enter the equal-date score, even small ones. Tail
  comparison uses absolute MSE saved. Fit and check the development
  rotation control only. To test its sensitivity, also subtract 0.15 log
  units (floor at zero) from **every** incoming target, then rerun the
  development fits and rotations with these synthetic outcomes. This
  corresponds to multiplying one plus the rate by about 0.86. It measures
  performance for one strong planted effect on this background.
- Check direction after keeping only the first forecast in each 10 s
  (greedy, measured from last kept onset), and after removing openings
  with either of the first two gaps below 15 ms, a screen from
  [T-90](../alignment.py). Refit on the surviving rows for each check
  separately. These checks do not replace the original score.
