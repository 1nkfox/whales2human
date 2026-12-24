# Plan: is a "surely different whale" sometimes the same whale, read with another spacing?

Written 24 December 2026, before the scores below were looked at. Owner @solucas1, with Claude Code agents. This is an **audit on used recordings**, not a new observation.

**The finding.** [#2310](https://github.com/DenisSergeevitch/whales2human/pull/2310) and [#2311](https://github.com/DenisSergeevitch/whales2human/pull/2311) (@abarsegov, both open) know large males again by the spacing of the pulses in their clicks. At the entrance of the Gulf of Maine the pace of a *surely different* whale 12 to 90 minutes earlier foretells a whale's pace by itself: +0.30 (0.14 to 0.44) on three seasons. Beside the whale's own past it adds nothing, and #2310 says so. The +0.30 still carries a second statement: hours of like pace are not only one whale heard twice.

**The rival.** One whale may show one spacing from one side and another from another side. Then the same whale, back 40 minutes later, counts as "another whale", and its own steady pace (+0.68) makes the +0.30. #2310 and #2311 name this doubt and leave it open. The one check there splits a track into every other click, which is the same side twice.

**Closest result:** "Close bearings carry much of it" in #2311. **Shared encounters:** all, the tables are theirs. **What tells the two apart:** how often a whale that is surely the same is read as two.

Tables of #2389 at `36414cc2`, by [`fetch.sh`](fetch.sh), checked by [`inputs.sha256`](inputs.sha256). Program [`other.py`](other.py), numpy only. No audio.

## Rules taken from `who.py` of #2310

- A track is a row of the pace table. Its spacing is clear if the best cepstrum peak between 4.3 and 9.0 ms has height 12 or more and is at least twice the next one there.
- Pairs: a later and an earlier track of different recordings, 0.2 to 1.5 hours apart. **One spacing:** best peaks less than 0.1 ms apart. **Two whales:** more than 0.3 ms apart, and neither shows a peak within 0.12 ms of the other's spacing that has height 4 or more and 0.15 or more of its own best. Else neither.
- Pace: log pace less the mean log pace of all tracks within 180 hours. The slope is least squares through 0, every foretold whale once, on the mean over its earlier whales.
- Entrance: `2022`, `2023`, `2024`. Inside the Gulf: the nine other names in `PACE`.

## Test 1, decides: a whale lost and found within a recording

A track often breaks: it ends, and later in the same recording of 5 to 9 minutes another begins on nearly the same bearing. Mostly that is one whale that paused, buzzed or turned. If a whale has two spacings, such pairs must show it.

- For each track with a clear spacing: the earlier tracks of its recording with a clear spacing that ended (`end`) no later than it began (`start`), with `bearing` less than 6 degrees off. The one that ended last counts, then the nearest in bearing. All twelve names together. There are 80 such pairs on 72 dates. **Their spacings have not been compared by us.**
- `q` = two whales / (two whales + one spacing). A true second whale on that bearing also counts as "two whales", so **q is an upper limit of misreading**, not an estimate.
- What a rate q makes: `T * q/(1-q) / N * own`. `N`: two-whale pairs at the entrance (1,515). `own`: slope on the own earlier pace (+0.680). `T`: one-spacing pairs (1,239) times `1 - c`, where `c` = 0.37 is the share of one spacing among pairs 24 to 72 hours apart over that at 0.2 to 1.5 hours. So `T/N * own` = 0.353, upper 97.5% end over 4,000 draws of dates 0.467. Misreading at a rate of 18, 30 and 46% would make a quarter, half and all of the +0.30.
- **Verdict.** *Misreading makes at most a quarter of the finding* if the Clopper-Pearson upper 97.5% end of q, put in with the upper end 0.467, gives 0.075 or less, also without the date with most pairs. Else *open*, and the upper end is reported. With all 80 judged this allows 4 "two whales".
- No vote: 3 and 12 degrees, entrance and inside alone, by length of the silence (under 60 s, to 120 s, longer), and the same rule for tracks on the same bearing 24 to 72 hours apart, which shows how often real different whales are read as two.

**Assumed:** a whale changes its side to the recorder within these minutes about as often as within 40 minutes. If it turns more in 40 minutes, the test says too little. This is its main weakness.

## Test 2, may refute: company

An earlier A and a later B, two whales by the tables. The pair is **anchored** if B's recording holds another track with A's spacing (under 0.1 ms), or A's recording another track with B's. Then both were there and B is not A misread. Misreading can hide only in unanchored pairs, and those would be closer in bearing.

- Close: less than 12 degrees apart. `s_a`, `s_u`: share close among anchored and unanchored pairs. `s_w` = 15.8%: the same for two whales 24 to 72 hours apart. `s_1` = 84.3%: true one whale, `(s_same - c*s_w)/(1-c)`, `s_same` = 59.2%.
- `m_lo = (s_u-s_a)/(s_1-s_a)`, `m_hi = (s_u-s_w)/(s_1-s_w)`, cut to 0 to 1 (`m_lo` = 0 if `s_1 <= s_a`). `E = m * unanchored share * own`.
- `b_a`, `b_u`: slopes on anchored and on unanchored earlier whales. `D = b_u - b_a`, chance by dealing the labels anew within dates 4,000 times.
- **Refuted:** lower 2.5% end of `E_lo` 0.15 or more, `D > 0` and `s_1 - s_a` 0.15 or more. **Survives:** upper 97.5% end of `E_hi` 0.075 or less and `b_a` 0.15 or more. Both also without the date with most anchored pairs. Else undecided. Dates are drawn 4,000 times.
- No vote: whole weeks, 6 and 25 degrees, anchors at least 12 degrees from their partner, two whales 0.5 ms apart, other lags, test seasons alone, inside the Gulf, one pair for each whale, only pairs where an anchor was possible.

If test 2 refutes and test 1 limits misreading to a quarter, the two disagree and the answer is **undecided**.

## Known before the score

Counts (1,515 pairs, 510 anchored on 79 dates), the numbers above, and all published results of #2310 and #2311. Not seen: q, `s_a`, `s_u`, `b_a`, `b_u`.

[Made-up worlds](gates.txt), 2,000 each, real tracks wrongly aligned:

- Test 1 passes in 98% if the rate is 2%, 62% at 5%, 9% at 10%, 0% at 20% and more. **So "open" would not mean that misreading is common.**
- Test 2 finds a finding that is all misreading in 100%, one that is half in 6%, and calls a true one refuted in 0%. If anchored whales also keep close it finds all misreading only in 4%. **It says "survives" in 68% of true worlds, below the 80% we asked for, and never if companions keep close.** So test 2 can refute but its "undecided" means little. This is why test 1 was added, before any score.
- "True value inside the bracket" fails for the null and the true finding only because the lower end of a share cannot go below 0.

## Why not a finding on the main list

Side by side, shared course and shared depth were tested against wrong bearings, strangers, range and echoes ([#1256](https://github.com/DenisSergeevitch/whales2human/pull/1256), [#1522](https://github.com/DenisSergeevitch/whales2human/pull/1522), [#2370](https://github.com/DenisSergeevitch/whales2human/pull/2370)). What is left there needs another site. W03 has three events. The slow click needs more males.
