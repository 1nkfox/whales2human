# Plan · Does 5R1 direction survive a strictly pre-call phase label?

Owner: @SeiOkami, Codex research slot 31. Adversarial audit of the exact exploratory events in [T-1947](../theories/current/way-down.md), using verified PR head `ef4e1b3e61aab969f6d49c865907b2b0b2ed9a14`. That result reports 5R1 on 55% of calls during descent and 0/91 during ascent at 60–250 m. The primary phase label uses movement from 10 s before through 10 s after the call. Does the association remain when phase uses only information before call onset? This reuses previously examined encounters; it is neither a new sample nor replication.

## Question and rival

The caller is the whale credited as wearer (`Focal=1`) in S19A; `guy_coda_type` defines the form. The outcome is whether a call is 5R1. The primary comparison is its rate during down versus up direction at matched depth. The rival is retrospective phase ascertainment: future pitch and depth change may help assign a call to “down” or “up.” A real association with movement already under way predicts the same contrast from pre-call movement. This cannot establish intention, a message, or listener response.

## Event set and sources

Reconstruct the exact #1947 wearer-event set and exclusions from S19A SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856` and S06 v2. Keep rows with `Focal` exactly `1.0`. Exclude every cross-tag same-call duplicate using #1947's fixed rule: same click count, maximum ICI difference `<3 ms`, at least three clock offsets within `<3 ms` of the modal offset. Exclude `sw106a` calls with `TsTo > 30625 s` because its tag came off and floated (the 2026-12-23 wear correction). No other exclusions or filled marks. Event key: source CSV row, normalized tag, and exact decimal timestamp.

S06 SHA-256 pins: `sw14_106a` 22565bea4ff573ea949fd30f37bd0ce32a242f5a995c503c2feaa39929d7460c; `sw14_106b` 88b6b45e4ea385677e16b4f85fd9c6f33e454b238437f91028de92d14ac9d8ae; `sw14_114b` f0a42b091984a804904e307dec6a76041d9007ec9c511731f23d9bd554a1fee6; `sw14_119a` 1b7cfcc18195c63bcd6e800f76269859ed84606be88e7f3a7a2a66c3b5648f48; `sw14_119b` 782295a97a144402a26f8b107704b21247c3b68ade1e96912a7e33f5c5942c4e; `sw15_061b` 3d3e087e4a81676b1d643f9f92687da0fd6879458521642f6cadafb7111f8861; `sw15_078a` d5ddb1935a153bfd8e9d95d2ba59e22f3a9465989e3c7f15a3b68f5ace7a011c; `sw15_078b` d72d1eebd2433a8ec2594ce3c06d864895f837611302fbe4b8da32d82c13d2ef; `sw15_078c` 88f7fb43f9a8c70a68f669f66cdd297755e5afd86631bfeb2da7005da54e9704; `sw15_085a` 4eb203ba4c8e54d6a8531677f4bcaae9f7388c2899bfa65f1e012993b87491bc; `sw15_090a` 3ea8e4faaeaba078b3497b354ee3f0212bd42bd3a08940d435ce816a0d1ec371; `sw15_090b` 277e832d6a0729ed0b7a0fae3a1127c0dbfc4d0a2aebe724612671b1613c7ff8; `sw15_097a` 10bc24d323132cfc7db2fbde61b60b9dd98e6ec460ed84d7e96b86cac378aac5; `sw15_100b` 4d379bf111dc7341e2115b9fc4dc101b877f0358a546630e89f8c696a008467b; `sw16_103a` 5a6a8e10032a2e332dacbd10a29df5ffca0023308f6287500fb1381a1717171d; `sw16_115b` e15234d27247d4f55229e7116210c88b654761db105df60cff16fb31ef0fe274; `sw16_134a` c325460e2ad22bbdc32c7c736cf769d5f2fdedbf7959d04efdc71ea652349ed6. Verify each against the project S06 ledger before use.

## Labels and fixed comparison

At event time `t=TsTo`, sample `j=int(t*fs)`, `w=int(10*fs)`, from S06 `pitch`, `p`, `fs`. Reproduce the centered #1947 label exactly: median pitch on `[j-w:j+w]`; speed `(p[j+w]-p[j-w])/20`. Down iff pitch `<−45°` and speed `>0.5 m/s`; up iff pitch `>+45°` and speed `<−0.5 m/s`; else other. Strict-prefix label: median pitch on `[j-w:j]`, speed `(p[j]-p[j-w])/10`, with identical cutoffs. Depth is `p[j]`. Do not smooth/interpolate, change thresholds, consult later samples, or alter call types. If a window is out of bounds or has a nonfinite source value, exclude that event from both paired views with an explicit reason.

Primary set: `60 < p[j] < 250 m`. Keep down, up and other distinct. For both centered and prefix labels report 5R1 numerator / all-call denominator / rate in each direction, plus per-tag and date breakdown. Print the paired transition table (centered category → prefix category). Primary descriptive effect is prefix-down rate minus prefix-up rate, placed beside the centered effect. No regression, alternative depth bands, threshold search, or form selection. Cluster interpretation by tag and date; calls/dive and five-minute stretches are dependent, not independent trials.

## Dates, gates, and decision

Dates are grouping metadata only. Parse S19A `Date` as Gregorian `DD-MM-YYYY` (for example `02-03-2015` means 2015-03-02); accept ISO Gregorian too. If Hebrew-calendar values occur, convert with pinned `convertdate==2.4.0`, preserving original text and normalized ISO date. Reject ambiguous or unparseable dates. Keep every view of a tag/date together.

Before interpreting prefix results, the centered reproduction gate must recover the corrected #1947 summary on these exact inputs: 196 eligible 5R1 calls after the wear bound, 98% down; in 60–250 m, 333 centered-down calls with 55% 5R1 and 91 centered-up calls with 0% 5R1. Print exact numerators; rounded percentages must agree by nearest integer with the pinned report. Also require no input hash mismatch, no unlogged exclusion, and independent checking of both window-index calculations and all denominators. If the centered result fails, stop and report the mismatch; do not tune filters.

Support for the retrospective-label rival: the matched-depth contrast disappears/reverses under prefix labels, and the transitions show the centered-down 5R1 events were not yet prefix-down. Evidence against that rival: positive down-minus-up contrast remains under prefix labels with similar event composition. Otherwise inconclusive. Other explanations remain, including shared activity, posture/respiration, and attribution errors. No inference on new dates or biological replication.

## Rights and replay

Use only credited S19A retagged annotations and S06 v2 pressure/posture. Keep raw inputs outside Git. S19A terms are unclear; cite/link and publish only allowed derived counts and locators. Exact replay command after clearance: `python -I experiments/way_down_prefix.py "$D/S19A/retag.csv" "$D/S06"`, Python 3.11+, NumPy and SciPy. A separate checker will recount hashes, source-row selection, centered and prefix labels, transitions and denominators. Stop on wrong versions, missing sensor coverage, unclear row/duplicate/wear handling, unparseable dates, or centered reproduction mismatch. All dates are spent; no blind groups exist. No scoring before Draft clearance.


