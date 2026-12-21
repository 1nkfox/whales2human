# T-1068 · Self-tests and gate, recorded before scoring

The [plan](remote-join-plan.md) was frozen at 09ac3e62. The scorer is [remote_join.py](remote_join.py).
`DATA_DIR` holds `Remote/` (checked against [paired-opening.sha256](paired-opening.sha256)) and the imported
modules, each checked by SHA-256 and imported unchanged:

- `t1056/remote_shortage.py`, T-1056 at 8dc0d7c4, `6ebd0ee5…`; its copy of `paired-opening.sha256` must equal ours
  byte for byte, and it checks `t465/own_cycle.py` (`d73c77da…`) itself;
- `t737/wearer_join.py`, T-737 at 28335894, `072d1df5…`;
- `t737/may_wearer_join.py`, T-737 at 28335894, `410b94fa…`.

Python 3.13.3, numpy 2.3.5, scipy 1.16.3, soundfile 0.13.1, xlrd 2.0.2.

## Self-tests

```sh
python3 -I experiments/remote_join.py "$DATA_DIR" --test
```

The first line is `wearer_join.py`'s self-tests and the `PASS` block is `may_wearer_join.py`'s, both unchanged.
Ours cover: roles (own codas Focal 1, cue codas Focal 0, unknown codas listed by first click and never rows);
censoring at an unknown coda only when E < s < stop, on T-1056's own test case; two listeners in one recording
with no duplicate flags; exact duplicate rows; the onset exposure on a hand example; planted join and reverse
effects through the whole path, with cases identical to T-1056's silences on both; and the verdict with the
encounter rule. Output, 51 s:

```
self-tests passed
PASS onset exactly at t sets z_on
PASS onset after t never sets z_on
PASS onset exactly at t - 1 is outside (t-1, t]
PASS end after t never sets z_end
PASS end exactly at t sets z_end
PASS moving a cue row's later clicks past t leaves z_on, b, w unchanged
PASS a cue row ending after t leaves z_end
PASS lag bins
PASS flagged W excludes (both wearer rows match the other tag)
PASS flagged row starting inside follow-up censors at its first click
PASS flagged row in [E-60, E] excludes the later origin
PASS flagged W' censors at its start, never an event
PASS unknown-end W excluded
PASS origin inside a blocked span excluded
PASS unknown-end other row gives an onset but no end
PASS own overlap excluded
PASS unknown-end other row censors follow-up at its first click (blocked span)
PASS shared-click row kept in primary, removed by the screen
PASS accounting reconciles
PASS planted join gives beta_on > 0 (1.854)
PASS planted reverse effect gives beta_on < 0 (-3.597)
PASS reverse effect never 'supported' (failed transfer)
PASS rotations = 0 (p None) cannot be supported
PASS all gates met gives supported
PASS failing shared-click gate blocks supported
PASS a negative date blocks supported
PASS E_own < 15 is an evidence gap
PASS beta <= 0 with HR upper < 1.5 fails
PASS Newton optimum at least as good as the coordinate grid
PASS penalised score is zero at the Newton optimum
PASS compressed and uncompressed designs agree
PASS rotation keeps every non-wearer row
PASS rotated onsets stay inside their cluster span
SELF-TEST OK
  synthetic join: events 833, O 688, E_own 198.60, beta_on 2.734
  synthetic reverse: events 855, O 0, E_own 191.34, beta_on -4.221
remote_join self-tests passed
```

## Choices where the plan is silent

Each was fixed before scoring.

1. **No cross-view duplicate rule.** `may_wearer_join.prepare` flags matching codas across tags of one date, which
   here would flag one listener's own codas against another listener's cues in the same recording. Each listener
   sheet is prepared alone, so no row is flagged; the shared-click labels are unchanged.
2. **Censoring at unknown codas.** Applied to T-737's cases after `build`, with T-1056's rule (the first unknown
   first click s with E < s < stop ends the case, censored). The gate checks that every case (listener, coda,
   start, length, event) equals T-1056's silences.
3. **Onset exposure.** The plan's "share of risk-set time with z_on = 1" is measured in seconds: the union of
   [o, o + 1) over cue first clicks o, inside each case's (E, E + L], over the total follow-up. An average over
   risk sets at event times would be E_own, which the gate must not print.
4. **Encounter rule.** Encounters with fewer than 10 events do not count. If no encounter has 10 events, the
   condition fails, as in T-737's `half`.
5. **Exact duplicate rows.** A row whose complete click sequence equals an earlier row's in the same worksheet
   (T-1056's order: first click, then worksheet row) is dropped, and the run restarts from the listeners
   (identity, roles, cases). The gate counts 78 (CETI23-037 38, CETI23-224 40), the figure T-1056's records cite.
6. **Lag split.** O and E_own for listener starts [0, 0.2] and (0.2, 1] s after the latest onset, from
   `may_wearer_join`'s lag bins with (0.2, 0.5] and (0.5, 1] summed. No fit per bin.
7. **Reported reruns** (duplicates removed, strict identity) print listeners, cases, events, O, E_own, β_on, HR and
   its profile interval. No rotations and no verdict.
8. **Steps of `may_wearer_join`'s run kept.** Strata by encounter and by listener, base fit, held-out gain per
   encounter, per-encounter fits, the dominant listener (largest event count), profile interval, approximate power
   and its "underpowered" note, shared-click screen and 499 rotations (seed 20261221). Its sensitivities outside
   this plan (cue (0.2, 1] fit, shared plus echo screens, the 0711 duplicate rule) are not run.
9. **T-1056's self-tests** are not part of `--test`; the gate reproduces its pipeline case by case instead.

## Gate, printed before scoring

```sh
python3 -I experiments/remote_join.py "$DATA_DIR" --gate
```

Run on 21 December 2026, 9 s, before any scored run. Output:

```
inputs: the three modules and the 66 Remote files match their SHA-256; worksheets 33, codas 1184, encounters 27
rows repeating an earlier row's complete click sequence (reported run only): 78 (CETI23-037 38, CETI23-224 40)
T-1056's pipeline: listeners 27, silences 321, events 192; expected 27, 321, 192: pass
== Listeners (T-737 tags): 27 in 16 recordings, 15 encounters
  CETI22-027 2.394 (CETI22-027): own 36, cue 38, unknown 17
  CETI23-037 2.813 (CETI23-037): own 10, cue 33, unknown 37
  CETI23-037 3.145 (CETI23-037): own 17, cue 24, unknown 39
  CETI23-109 2.693 (CETI23-109): own 8, cue 8, unknown 10
  CETI23-157 3.117 (CETI23-157): own 14, cue 0, unknown 4
  CETI23-164 3.644 (CETI23-164): own 8, cue 2, unknown 7
  CETI23-184 3.124 (CETI23-184): own 11, cue 0, unknown 2
  CETI23-203 2.652 (CETI23-203): own 25, cue 42, unknown 35
  CETI23-203 3.122 (CETI23-203): own 24, cue 42, unknown 36
  CETI23-203b 3.162 (CETI23-203): own 10, cue 18, unknown 13
  CETI23-205 2.728 (CETI23-205): own 9, cue 0, unknown 2
  CETI23-213 2.901 (CETI23-213): own 13, cue 3, unknown 9
  CETI23-222 1.825 (CETI23-222): own 19, cue 126, unknown 27
  CETI23-222 2.176 (CETI23-222): own 17, cue 129, unknown 26
  CETI23-222 3.491 (CETI23-222): own 9, cue 138, unknown 25
  CETI23-223 2.867 (CETI23-223): own 28, cue 98, unknown 82
  CETI23-223 3.495 (CETI23-223): own 11, cue 117, unknown 80
  CETI23-223 4.520 (CETI23-223): own 8, cue 120, unknown 80
  CETI23-223 4.962 (CETI23-223): own 8, cue 120, unknown 80
  CETI23-224 2.712 (CETI23-224): own 14, cue 67, unknown 16
  CETI23-224 2.884 (CETI23-224): own 10, cue 77, unknown 10
  CETI23-224 3.269 (CETI23-224): own 16, cue 71, unknown 10
  CETI23-224 3.417 (CETI23-224): own 22, cue 58, unknown 17
  CETI23-225 2.879 (CETI23-225): own 13, cue 30, unknown 9
  CETI23-225 3.481 (CETI23-225): own 14, cue 26, unknown 12
  CETI23-232 3.343 (CETI23-232): own 10, cue 0, unknown 0
  CETI23-239 3.404 (CETI23-239): own 16, cue 5, unknown 11
own codas: focal unknown 0, unknown end 0, duplicate flag 0, own overlap 69, origin blocked 0, no follow-up 10, retained 321; sum 400 of 400
cases 321, events 192, censored 129 (60 s 1, cluster end 4, unknown coda 124)
cases identical to T-1056's silences (listener, coda, start, length, event): yes
-- by encounter: listeners, cases, events
   CETI22-027: 1, 36, 31
   CETI23-037: 2, 13, 0
   CETI23-109: 1, 8, 3
   CETI23-157: 1, 11, 8
   CETI23-164: 1, 7, 4
   CETI23-184: 1, 6, 5
   CETI23-203: 3, 52, 32
   CETI23-205: 1, 7, 6
   CETI23-213: 1, 9, 5
   CETI23-222: 3, 43, 22
   CETI23-223: 4, 53, 27
   CETI23-224: 4, 29, 15
   CETI23-225: 2, 25, 18
   CETI23-232: 1, 8, 8
   CETI23-239: 1, 14, 8
encounters with >= 10 events: 6
onset exposure (share of risk-set time with z_on = 1): 218.752 of 1587.221 s = 0.137821; by encounter: CETI22-027 0.0996, CETI23-037 0.1379, CETI23-109 0.1100, CETI23-157 0.0000, CETI23-164 0.0161, CETI23-184 0.0000, CETI23-203 0.0850, CETI23-205 0.0000, CETI23-213 0.0322, CETI23-222 0.2749, CETI23-223 0.1539, CETI23-224 0.1370, CETI23-225 0.2287, CETI23-232 0.0000, CETI23-239 0.0063
cue rows removed by the shared-click screen: 0 of 1392
GATE: pass
```

## Independent recount: gate output, printed before scoring

[remote_join_check.py](remote_join_check.py) was written by a separate agent from the plan and T-737's holdout plan, without reading the scorer or `may_wearer_join.py`. Its gate matches the scorer's counts.

```text
python3 -I experiments/remote_join_check.py "$DATA_DIR" --gate
inputs: remote_shortage.py, wearer_join.py and the 66 Remote files match; worksheets 33, codas 1184
== Gate (counts only)
listeners 27 in 16 recordings, 15 encounters; own 400, cue 1392, unknown 696
own codas 400: own overlap 69, no follow-up 10, retained 321; sum 400
cases 321, events 192, censored 129 (cluster end 4, 60 s cap 1, unknown coda 124); activity clusters 34
onset exposure: share of risk-set time with z_on = 1: 0.137821
shared-click screen: cue rows removed 0 of 1392
-- by encounter: cases, events
   CETI22-027: 36, 31
   CETI23-037: 13, 0
   CETI23-109: 8, 3
   CETI23-157: 11, 8
   CETI23-164: 7, 4
   CETI23-184: 6, 5
   CETI23-203: 52, 32
   CETI23-205: 7, 6
   CETI23-213: 9, 5
   CETI23-222: 43, 22
   CETI23-223: 53, 27
   CETI23-224: 29, 15
   CETI23-225: 25, 18
   CETI23-232: 8, 8
   CETI23-239: 14, 8
-- by listener: cases, events
   CETI22-027 2.394: 36, 31
   CETI23-037 2.813: 5, 0
   CETI23-037 3.145: 8, 0
   CETI23-109 2.693: 8, 3
   CETI23-157 3.117: 11, 8
   CETI23-164 3.644: 7, 4
   CETI23-184 3.124: 6, 5
   CETI23-203 2.652: 24, 16
   CETI23-203 3.122: 20, 12
   CETI23-203b 3.162: 8, 4
   CETI23-205 2.728: 7, 6
   CETI23-213 2.901: 9, 5
   CETI23-222 1.825: 17, 9
   CETI23-222 2.176: 17, 7
   CETI23-222 3.491: 9, 6
   CETI23-223 2.867: 27, 18
   CETI23-223 3.495: 11, 4
   CETI23-223 4.520: 7, 3
   CETI23-223 4.962: 8, 2
   CETI23-224 2.712: 7, 2
   CETI23-224 2.884: 5, 2
   CETI23-224 3.269: 8, 4
   CETI23-224 3.417: 9, 7
   CETI23-225 2.879: 12, 8
   CETI23-225 3.481: 13, 10
   CETI23-232 3.343: 8, 8
   CETI23-239 3.404: 14, 8
GATE: T-1056's listeners, silences and events (27, 321, 192): reproduced
```
