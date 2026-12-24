# Plan: which published results change when the drifting posture is put right?

@sergey-nechaev with Claude Code (Opus 5.6) · 24 December 2026 · written before any run below

## Question

On 11 of the 27 [S06](../../SOURCES.md#s06-depth-and-posture) tags the published `pitch` and `head` drift through the dives although the tags sat still, and on three more they are off by 20 degrees or more for whole dives ([#2647](https://github.com/DenisSergeevitch/whales2human/pull/2647)). `put_right` of [frame.py](../nose-axis/frame.py) repairs both. Here the published programs that read them are run again with the repaired values. This checks our records and says nothing new about whales.

## Already seen

The output of many of these programs on the files as published, from the audits of [depth faults](../fault-audit/README.md) and of [the compass](../compass-audit/README.md), and the rules and deciding values of the 135 programs in [decisions.csv](../compass-audit/decisions.csv). No published program has been run with the repaired posture by me.

## Which programs

All at `main` commit `bf37bffd4`.

- **A program counts** if it names `loadmat`, `whosmat`, `prh1` or `S06` and has `pitch` or `head` in quotes, or if it imports such a program, directly or through others. The programs of #2647 itself are left out. That gives 611 programs.
- **Its published commands** are the lines in the shell blocks of the tracked `.md` files that call it: **730 commands of 502 programs.** The other 109 programs have no published command. They are listed and not run.

**Added on 24 December at 14:00 UTC, when 220 commands of the list above had run and none of the list below.** The list is too short, for the reason that already cost the compass audit a round: a program can get its reader without an `import` line.

- **Second list:** a program that loads a counted program by its path (`importlib`, `runpy`, `exec`), or whose command names one as an argument, directly or through others. Two programs come in by hand because they write the names in another way: `buzz_arrival.py` in one string and `buzz-arrival/check.py` as an attribute. That gives 223 more programs.
- **Their commands** are the published ones and those of the compass audit's [commands.csv](../compass-audit/commands.csv), which took some from tables and plans. The same table has a command for 7 of the 109 programs above. Together **285 commands of 210 programs**, run with all rules below. 122 programs of both lists remain without a command.
- 110 programs of the compass audit are left out because neither `pitch` nor `head` stands in their text in any form I searched for.

## Runs

Each command runs in a copy of the repository, without network and without write access outside its own folder, for at most ten minutes, twice:

- **raw**, the files as published,
- **turned**, where `loadmat` returns `pitch` and `head` as `put_right(d, tag)` gives them with its default settings. That changes 14 tags: 106b, 114b, 061b, 061c, 090a, 090b, 090c, 091a, 100a, 103a, 115a, 133a, 133b and 134a, and on 106b and 114b only the pitch. Everything else stays as published: depth with its faults, `A`, `M`, and `roll`, `Aw` and `Mw`, for which there is no repair. 115b stays as published too. Checksums still see the original file.

A log records which of the five fields a run was handed for one of the 14 tags. A command is **tested** if it was handed `pitch` or `head` of at least one of them and both runs end alike. If it was handed `roll`, `Aw` or `Mw` too, it is marked, because then it mixes repaired and published values. All others are listed with the reason.

If the output differs, the raw command runs again. If the two raw outputs differ, the program is random and I compare by hand.

## What counts as a change

- **Output differs:** the texts or tables differ after times and paths are removed.
- **Verdict changes:** the study's own written rule gives another answer on the repaired numbers, such as a gate passed or failed or a p value on the other side of its limit. I read the page for the rule. For the 135 programs above I take the rule and the deciding value from decisions.csv.
- If the raw run does not give the published number, I say so and draw no conclusion.
- **If a verdict changes**, I run the command with the pitch alone and with the heading alone. The repair of the heading has weak support, so a change that hangs on it is reported as open.

I report every program whose output differs, and for every study with such a program the deciding value before and after. If a verdict changes I tell the owner in the PR of the study and do not edit their page.

## Guess

More than half of the tested programs give another output. At most four studies change their verdict, because most of them compare a few seconds or minutes, and the drift is slow.

## Not covered

Programs that read the files without `loadmat`. Programs that need inputs I lack, such as sound. Tables made earlier from a posture. Results that rest on roll. Same output does not show that a study is right.

## Changed on 24 December 2026, 14:31 UTC, while the runs go on

The review of [#2647](https://github.com/DenisSergeevitch/whales2human/pull/2647#pullrequestreview-6497383338) showed that ten files drift, not eleven. In `sw16_133b` the published angles change only between dives, and nothing shows that this tag sat still. `put_right` therefore now repairs only its first dive, 2,343 to 2,962 s. I had taken the version that held its turn fixed to the end.

From 14:27:39 UTC the turned runs use the corrected version. 44 commands had been handed the older angles of this tag, out of 653 finished by then. I set their results aside and run them again, raw and turned. The other 13 tags are repaired as before.

I had already looked at many of the results. None of them had changed a verdict so far.
