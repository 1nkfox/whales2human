# T-1765 follow-up · Gulf coda concentration after the screen window

@SeiOkami with Codex · exploratory reanalysis of already reported outcomes · plan frozen before this re-count

## Question and limit

Do the three hours named in T-1765 for their high counts of accepted codas still have more accepted codas after the first 50 seconds, compared with selected hours having comparable first-50-second screen yield? This asks whether the reported local concentration is visible in time not used by the initial screen, after matching the screen's coda/run count and equal recording exposure. It is exploratory: the three focus hours were identified from the already published second look, so this is neither a held-out test nor a biological replication. It applies only to the 40 selected, fully read hours and says nothing about the 3,024 other hours.

## Records and provenance

Use only checked-in derived CSVs from T-1765 and its second look: `gulf-codas-hours.csv` (selected hour and encounter), `gulf-codas-minutes.csv` (screen counts from the first 50 s of each hourly file), `gulf-codas.csv` (machine-call rows), and `gulf-codas-second.csv` (the existing second-look card labels). SHA-256 at plan time: hours `d29ba21d5b6f6b3b6d1149b8a6410cffc5d43ebfd46f610082bfba98ccf81ceb`; minutes `612fe3855668568b975c173121de5dbf33269713aaf9cedfc81974548482db72`; calls `de93f4419e1d7869c4d737a918eca5664a5bd64fdb7a2aa0356ba2567db0679d`; second-look cards `dc16ebe1a0ace153f871089ce82a314d74aef3f6fcd2698db4f22abd546013e`. Underlying source is SRHGOM (BOEM, Cornell and WHOI via NOAA/NCEI); the source ledger records NCEI citation, distribution and liability terms. No audio or location data will be copied or used.

## Frozen comparison

The sampling unit is one one-hour file; the grouping unit is the T-1765 encounter ID, which already combines selected hours less than 12 hours apart. Exposure is the common 3,550 seconds from elapsed second 50 inclusive to 3,600 exclusive. Screen yield is `coda + run` in `gulf-codas-minutes.csv` for the matching hour (first 50 seconds only).

Focus hours, fixed from the published T-1765 account of the 82 accepted codas: `2018-06-28T10:49:44`, `2018-07-04T00:52:24`, and `2018-07-09T10:55:00`. For each, choose the three nearest unused non-focus hours whose screen yield differs by at most one call, whose encounter is not any of the three focus encounters and has not already been used for another control. Process focus hours in timestamp order; rank eligible controls by absolute screen-yield difference, then timestamp ascending. If fewer than three controls are available for any focus hour, declare the comparison infeasible without widening the match.

Outcome per hour is the number of second-look cards with `what` in `{loud,both,run}`, `yes == 2`, that match a `gulf-codas.csv` row on exact hour, start rounded to four decimals and click count, where the matched row has `kind == coda` and start is at least 50 and below 3,600 seconds. The same fixed accepted-call set and matching key used by `gulf_codas_second.py` apply; no ambiguous, singly accepted, hidden or sham card is counted. Report each focus hour against the median count in its three matched controls, the pooled focus/control rate ratio (equal exposure per hour), all encounter-level counts, and leave-one-focus-encounter-out pooled ratios.

## Decision rule and command

The narrow concentration survives this screen-yield control only if all three focus-hour counts strictly exceed their own matched-control medians. Any tie or lower count fails this criterion. A missing match for any focus hour is “infeasible”; do not replace or relax criteria. The exact replay command after implementing the small independent counter is `python -I experiments/gulf_coda_screen_control.py`. This analysis can distinguish later accepted-call concentration from simple first-50-second screening yield within these selected hours; human validation is threshold-selected and incomplete, so neither outcome estimates population call rates. Candidate acceptance can still depend on level, waveform and species, and recording days may involve the same whales.

