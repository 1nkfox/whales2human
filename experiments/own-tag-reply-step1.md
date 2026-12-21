# Run of T-208's plan: step 1 output before any reply timing

Printed by `own_tag_reply.py` (first implementation) at the commit that adds this file. The second implementation, `own_tag_reply_check.py`, printed the same counts, anchors, clock and checks for every pair, in both modes.

Frozen plan (`--step1`):

```text
run (frozen plan)
== 2014-04-16 sw106a/sw106b: rows 105/68
   nominal Delta (TagOn A - TagOn B) -12898 s; candidates 0
   STATUS: not built (no candidates)
== 2014-04-24 sw114a/sw114b: rows 1/50
   nominal Delta (TagOn A - TagOn B) -4286 s; candidates 0
   STATUS: not built (no candidates)
== 2014-04-29 sw119a/sw119b: rows 95/94
   nominal Delta (TagOn A - TagOn B) -1870 s; candidates 69
   window -0.173200 to 2.826800 s; in window 69; matches 69: A 6, B 15, conflict 37, third 11
   anchors 5
   STATUS: not built (fewer than ten anchors)
== 2015-03-19 sw078a/sw078b: rows 182/14
   nominal Delta (TagOn A - TagOn B) -4883 s; candidates 0
   STATUS: not built (no candidates)
== 2015-03-19 sw078a/sw078c: rows 182/58
   nominal Delta (TagOn A - TagOn B) -6066 s; candidates 0
   STATUS: not built (no candidates)
== 2015-03-19 sw078b/sw078c: rows 14/58
   nominal Delta (TagOn A - TagOn B) -1183 s; candidates 4
   window -59.615700 to -56.615700 s; in window 4; matches 4: third 4
   STATUS: not built (fewer than five matches)
== 2015-03-31 sw090a/sw090b: rows 333/295
   nominal Delta (TagOn A - TagOn B) 2150 s; candidates 0
   STATUS: not built (no candidates)
== 2015-04-01 sw091a/sw091b: rows 119/128
   nominal Delta (TagOn A - TagOn B) -2010 s; candidates 59
   window 9.755200 to 12.755200 s; in window 57; matches 57: A 25, B 24, conflict 6, third 2
   anchors 23
   clock offset = -2000.291567 + 0.000006125 t; residual median |r| 0.080 ms, max |r| 1.065 ms
   file medians (ms): sw091a002_7862 0.061 (n 6), sw091a002_7973 -1.028 (n 3), sw091a003_15105 -0.103 (n 6), sw091a003_15145 0.013 (n 8)
   per-file steps > 2 ms: 0; per-file clocks fitted: 0
   order check: 1.000000 of anchors with travel > -0.5 ms -> pass; anchor travel median 0.400 ms
   distance fixes 49: median 1.354 m, min -1.196, max 4.645
   depth check: 49 of 49 checked fixes pass (1.000000); unchecked 0 -> pass
   STATUS: built
== 2015-04-10 sw100a/sw100b: rows 47/173
   nominal Delta (TagOn A - TagOn B) -2751 s; candidates 0
   STATUS: not built (no candidates)
== 2016-05-12 sw133a/sw133b: rows 52/157
   STATUS: not built (no TagOnTime)
table agreement on scored tags ['sw091a', 'sw091b']: 245 of 245 paired rows within 1 ms on start and first gap; exceptions 0
```

Amendment A (`--step1 --hour`):

```text
run (Amendment A: whole-hour nominal)
== 2014-04-16 sw106a/sw106b: rows 105/68
   nominal Delta (TagOn A - TagOn B + k * 3600 s) -12898 s (k 0); candidates 0
   STATUS: not built (no candidates)
== 2014-04-24 sw114a/sw114b: rows 1/50
   nominal Delta (TagOn A - TagOn B + k * 3600 s) -4286 s (k 0); candidates 0
   STATUS: not built (no candidates)
== 2014-04-29 sw119a/sw119b: rows 95/94
   nominal Delta (TagOn A - TagOn B + k * 3600 s) -1870 s (k 0); candidates 69
   window -0.173200 to 2.826800 s; in window 69; matches 69: A 6, B 15, conflict 37, third 11
   anchors 5
   STATUS: not built (fewer than ten anchors)
== 2015-03-19 sw078a/sw078b: rows 182/14
   nominal Delta (TagOn A - TagOn B + k * 3600 s) -4883 s (k 0); candidates 0
   STATUS: not built (no candidates)
== 2015-03-19 sw078a/sw078c: rows 182/58
   nominal Delta (TagOn A - TagOn B + k * 3600 s) -2466 s (k 1); candidates 9
   window -0.886200 to 2.113800 s; in window 9; matches 9: A 5, B 3, third 1
   anchors 0
   STATUS: not built (fewer than ten anchors)
== 2015-03-19 sw078b/sw078c: rows 14/58
   nominal Delta (TagOn A - TagOn B + k * 3600 s) -1183 s (k 0); candidates 4
   window -59.615700 to -56.615700 s; in window 4; matches 4: third 4
   STATUS: not built (fewer than five matches)
== 2015-03-31 sw090a/sw090b: rows 333/295
   nominal Delta (TagOn A - TagOn B + k * 3600 s) -1450 s (k -1); candidates 169
   window 0.194300 to 3.194300 s; in window 169; matches 169: A 61, B 13, conflict 8, third 87
   anchors 1
   STATUS: not built (fewer than ten anchors)
== 2015-04-01 sw091a/sw091b: rows 119/128
   nominal Delta (TagOn A - TagOn B + k * 3600 s) -2010 s (k 0); candidates 59
   window 9.755200 to 12.755200 s; in window 57; matches 57: A 25, B 24, conflict 6, third 2
   anchors 23
   clock offset = -2000.291567 + 0.000006125 t; residual median |r| 0.080 ms, max |r| 1.065 ms
   file medians (ms): sw091a002_7862 0.061 (n 6), sw091a002_7973 -1.028 (n 3), sw091a003_15105 -0.103 (n 6), sw091a003_15145 0.013 (n 8)
   per-file steps > 2 ms: 0; per-file clocks fitted: 0
   order check: 1.000000 of anchors with travel > -0.5 ms -> pass; anchor travel median 0.400 ms
   distance fixes 49: median 1.354 m, min -1.196, max 4.645
   depth check: 49 of 49 checked fixes pass (1.000000); unchecked 0 -> pass
   STATUS: built
== 2015-04-10 sw100a/sw100b: rows 47/173
   nominal Delta (TagOn A - TagOn B + k * 3600 s) -2751 s (k 0); candidates 0
   STATUS: not built (no candidates)
== 2016-05-12 sw133a/sw133b: rows 52/157
   STATUS: not built (no TagOnTime)
table agreement on scored tags ['sw091a', 'sw091b']: 245 of 245 paired rows within 1 ms on start and first gap; exceptions 0
```

Development (`--dev`, frozen plan):

```text
######## development: reply test on 0 built pairs
VERDICT: failed instrument (no development pair passed step 1)
```
