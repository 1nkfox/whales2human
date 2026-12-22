# W02 held test on unreleased tags: a package for data holders

[Plan](plan.md) · [runner](w02_steward.py) · [W02](../../discoveries/dive.md) · owner @egbred · [#PR](https://github.com/DenisSergeevitch/whales2human/pull/PR)

## For the data holder (one page)

**What it is.** One frozen rule from [W02](../../discoveries/dive.md), run on your own computer. When a tagged sperm whale's coda starts fast (first to fifth click in under 0.5 s), does the caller stay below 10 m for at least 20 minutes? On the development tags this held on 19 of 20 fast openings against 2 of 25 slower ones. Every public tag with depth has now been used, so only unreleased tags can test the rule on new dates. The script prints counts. No data leaves your machine unless you send the printout.

**What you need.** Python 3.9 or later with NumPy and SciPy. No network. Per tag:

- depth in metres (or pressure converted to depth with your calibration), sampled at a regular rate on the tag clock;
- coda annotations on the same clock, saying which codas the tag wearer made, and including the other whales' codas;
- the recording date. Optional: a documented release time, and clock offsets between tags of the same day.

**Which tags.** Any tag except those from the 14 dates already public (2014-04-16, 04-24, 04-29; 2015-03-02, 03-19, 03-26, 03-31, 04-01, 04-07, 04-10; 2016-04-12, 04-24, 05-12, 05-13) and the 27 deployments of the public Jacobs et al. (2024) release; the script refuses those. Please also leave out tags on which you have already compared coda timing with the time to the next surfacing. A decisive run needs about **20 trips on 3 or more new dates** (a trip is the first eligible wearer coda of a deep excursion). At past yields that is about 4 to 9 recording days. The inventory step counts this for you.

**Steps.**

1. Convert your files to the schema below.
2. `python3 -I w02_steward.py --inventory DIR`. It counts eligible trips per date and does not look at any outcome. Run it as often as you like while choosing tags, until it prints `plan request (...): met`.
3. `python3 -I w02_steward.py --score DIR`, **once**, on the same files.
4. Send the printed block, or post it in the request thread.

**Time.** Conversion with your own scripts: probably an hour or two. Each run takes seconds (about 10 s for 12 tags on a 2019 laptop).

**What we see.** Only the printout: counts per date with an opaque label and the year (D1, D2, ...), the totals, the verdicts and SHA-256 hashes of the inputs. No times, depths, tag names, coda keys, positions or identities. The script writes no file. You can check that by reading it (about 500 lines) or with `self_test.py`.

### Input schema (one folder)

`tags.csv`, one row per tag:

| Column | Meaning |
| --- | --- |
| `tag` | Any key you like (never printed) |
| `date` | Recording date, `YYYY-MM-DD` (only the year is printed) |
| `depth_file` | Path of the tag's depth file, relative to the folder |
| `fs_hz` | Depth sample rate |
| `t0_s` | Tag-clock time of the first depth sample (default 0) |
| `release_s` | Optional. Documented release time on the tag clock (recovery, VHF or logger record). The script stops 30 s before it. Leave blank if unknown: the record then ends 60 s after the last sample deeper than 10 m |
| `clock_offset_s` | Optional but important when two tags share a date: seconds to add to this tag's clock to reach a clock common to that date |

Depth file: a header line `depth_m`, then one value per sample at `fs_hz`, positive downwards. Leave a line blank for a missing sample. Any regular rate works; W02 used 10 Hz. Below 2 Hz the rule's 0.5 s median smoothing has no effect (plan, "Which rule is frozen").

`codas.csv`, one row per coda:

| Column | Meaning |
| --- | --- |
| `tag` | Key from `tags.csv` |
| `coda_id` | Any unique key (never printed) |
| `wearer` | `1` if the tag wearer made it, `0` if another whale did, blank if unknown |
| `start_s` | First click, tag clock, seconds |
| `ici_s` | The inter-click intervals in seconds, separated by spaces |
| `n_clicks` | Optional; defaults to the number of intervals plus one |

### Converting common formats

- **DTAG `prh` files** (`p` in metres, `fs`): `prh_to_depth()` in [`convert_public.py`](convert_public.py) writes the depth file and returns `fs`. When coda times are seconds from the start of the recording, as in DSWP annotations (`TsTo`), `t0_s` is 0.
- **CETI logger exports**: convert pressure to depth with your own calibration, put it on a regular grid (blank for gaps), and set `t0_s` to the time of the first sample on the clock of the coda annotations.
- **Coda tables** such as DominicaCodas (`TsTo`, `nClicks`, `ICI1`...): `start_s` = `TsTo`, `ici_s` = the intervals, `wearer` from the focal flag. `table_to_codas()` in the same file writes the rows. For click-time lists, `start_s` is the first click and `ici_s` the differences.
- Use the caller attribution you would use anyway, made without looking at the dives. Keep the other whales' codas: the script needs them to screen out disputed or doubled credits and to estimate clock offsets.

## For the maintainer

**What is frozen.** The rule is the one #876 tested ([`w02-later-plan.md`](../w02-later-plan.md), implemented by [`w02_later.py`](../w02_later.py) at the #876 merge). The runner copies its selection and scoring code. The [plan](plan.md) adds one stricter guard: shared descents of two tagged whales count once (G1, from #876's second review), and the reported outcome is the weaker of the verdict with and without G1. It also fixes the order of a run: an outcome-blind inventory as often as needed, then a single score run on the same input hashes.

**Self-test.** `self_test.py` converts #876's public inputs and runs the runner on them. It reproduces every published count: development 19/20 against 2/25, sound 42/45, movement 43/45, within-tag expectation 26.24, and 44 of 45 manifest rows (1550 for 1553); later dates 14 trips, 9/9 against 2/5, p 0.02747, HELD; with sw103a 18 trips, 9/9 against 4/9, 14/18, movement 16/18, p 0.01471, WEAKENED. It also reproduces #876's readouts: Clopper–Pearson 52.4–93.6 %, always "away" 13/18, the 6 disagreements, without 1 April FAILED, and the two shared 1 April descents. The runner's trips are identical to `w02_later.py`'s, trip by trip. Without `--allow-spent` it refuses these dates.

**How a result would be recorded.** We would put the holder's printout, unedited, into a new PR under `experiments/w02-steward/`, with a LOG row, a DISCOVERY_REVIEWS entry and a "held test on new tags" section in [dive.md](../../discoveries/dive.md). The runner hash in the printout must equal the committed file's, and the inventory and score printouts must show the same input hashes. Only `CALLER OUTCOME: HELD` would lead us to propose moving CALLER from *found* to *held*. The decision would stay with the maintainer.

**What it can show.** That the opening forecast held, or did not, on recordings that were not used to choose the rule, under the same thresholds as #876.

**What it cannot show.**

- Others cannot replay a holder-only run. We can check the arithmetic and the code version, but not the inputs, the caller attribution, or that the tags were chosen before scoring.
- It does not separate the opening from the caller's movement. On the later dates movement matched or beat the rule (#876), so a held result would leave CALLER short of *settled*.
- A failure on another population or tag type could reflect calibration or annotation differences as well as the whales.

**What would make it checkable.** The holder could publish, with the counts:

1. the full printout, which carries SHA-256 hashes of every input file, of the runner, and of the trip table (tag, coda key and the three decisions);
2. a statement of how tags were chosen, and that the inventory and score runs used the same inputs;
3. later, or to a named second analyst under the same terms, the inputs themselves. Re-running would then have to reproduce every hash and count.

**Precedent and routing.** The T01 data page ([paired-data.md](../../theories/current/paired-data.md), #147) already proposes that "an owner could run the frozen check privately". The open [#1476](https://github.com/DenisSergeevitch/whales2human/pull/1476) lists the holders' tags as outreach targets. Requests to Project CETI and DSWP are coordinated in the [#26 thread](https://github.com/DenisSergeevitch/whales2human/pull/26), the S28V audio request in [#63](https://github.com/DenisSergeevitch/whales2human/pull/63), and new data in issue [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062). This package adds no new contact.

## Replay

Set `D` to a folder that holds `S01/sperm-whale-dialogues.csv`, `S01/retag.csv` (the S19A table) and the 22 `S06/*prh*.mat` files of [`w02-later.sha256`](../w02-later.sha256), and `W` to an empty work folder outside the checkout.

```sh
(cd "$D" && shasum -a 256 -c -) < experiments/w02-later.sha256
python3 -I experiments/w02-steward/power.py                     # design calculation 1
python3 -I experiments/w02-steward/self_test.py --dialogues "$D/S01/sperm-whale-dialogues.csv" \
    --retag "$D/S01/retag.csv" --tags "$D/S06" --work "$W"      # ends with ALL PASS
python3 -I experiments/w02-steward/power_dates.py "$W"          # design calculation 2
python3 -I experiments/w02-steward/w02_steward.py --score "$W/a1" --allow-spent
```

Tested with Python 3.10.4, NumPy 2.2.6 and SciPy 1.15.3. The self-test takes about 90 s, `power.py` 15 s and `power_dates.py` 50 s. The last command prints the example block below, marked as a replay on spent dates.

<details><summary>Example printout (public later dates with sw103a, a replay)</summary>

```text
W02 holder run · SCORE (run once) · rule experiments/w02_later.py at the #876 merge (26405685)
runner sha256 0de50e138ed9cbeacd93f14109717ba86e801f871563a5f68ec7a87505624a9e · Python 3.10.4, NumPy 2.2.6, SciPy 1.15.3
inputs: 10 tags on 7 dates; years 2015, 2016
  tags.csv  927246ee1a8c615e361a4b6efe47b36a4859fc5caa120bba5fa449b1669f887b
  codas.csv 0370e0b35347a5458f68723dd3de4b77b19472870be88dc669d982f484aa6ecf
  depth file 1: 018dd4ef4cae772d8cef81dfeff71c3804d064bd709ccd4dbd535a56148c534a
  depth file 2: 199a778e472ff4b3695ca0cda401b6450dc68cf408abe5559f37abeb77156aca
  depth file 3: 5c12836e4dc173c456f7d7a368006a7092c0fa5e9dfff364d99bb83ddac319fa
  depth file 4: 88a9355f9b34e4466162ac896c6b22578c405c0fb3403b5809cbfc75ed631f85
  depth file 5: 9ee1fe3c0eaca5157921c1f6ec5e985fab00fe76c872a7c412fa7557f26d5731
  depth file 6: ac81c2966948f91cb79dc99e93b80c544bb20ab0150f2fc96f54bbbb672b1ec8
  depth file 7: b783f80255b10cc456cfe2032ba3f898dabc8cf5bccf6a709fe7dec8a01f76fd
  depth file 8: bfa2f2e660979a8a2e196fed3ac4739a4e3d07aa89798208a829998b0c94c21e
  depth file 9: d398848a493d3a4944b6085da78bb03617cccb928f4e8c3fcc9b6d9ecbdbcef0
  depth file 10: d551ab4fa90fe8fec3fee99dbb1ab4c0d9babe0c7f828e450d9c15dd112584e6
  inputs digest e9f02b5d0c5bdd0eb9ae4101c359296694c5ab6dd1bffa187b05974c391adedf
SPENT DATES: 10 tag(s) are on already-scored dates. This is a replay, NOT a held test.
codas: 308 wearer rows, 636 other or unattributed rows; 56 rows excluded by the duplicate and click-conflict screens
selection: eligible call excluded (duplicate or conflict) 2
G1 shared descents: 2 linked trip pairs, 1 unaligned same-date tag pairs with trips, 1 tags dropped

per date: trips · fast away/fast · slower away/slower · sound correct · movement correct
  D1 (2015): 7 · 5/5 · 0/2 · 7 · 6
  D2 (2015): 1 · 1/1 · 0/0 · 1 · 1
  D3 (2015): 4 · 2/2 · 1/2 · 3 · 4
  D4 (2016): 4 · 0/0 · 2/4 · 2 · 4
  D5 (2016): 0 trips
  D6 (2016): 1 · 1/1 · 0/0 · 1 · 0
  D7 (2016): 1 · 0/0 · 1/1 · 0 · 1

FROZEN RULE, all trips: 18 trips on 6 dates; fast 9/9 away, slower 4/9 away; difference +0.556; sound 14/18; movement 16/18; Fisher one-sided p 0.01471; WEAKENED
FROZEN RULE, after G1:  14 trips on 6 dates; fast 5/5 away, slower 4/9 away; difference +0.556; sound 10/14; movement 12/14; Fisher one-sided p 0.06294; WEAKENED
CALLER OUTCOME (weaker of the two): WEAKENED
  (spent dates: a replay, not a held test)

reported, not deciding:
  sound 14/18, Clopper-Pearson 95% 52.4% to 93.6%; always 'away' 13/18
  largest date 7/18 trips
  without D1 (2015): FAILED
  without D2 (2015): WEAKENED
  without D3 (2015): WEAKENED
  without D4 (2016): HELD
  without D6 (2016): WEAKENED
  without D7 (2016): HELD
  within-tag exchange: expected correct 11.17; assignments reaching 14: 1/12
  movement (descending >= 0.9 m/s): correct 16/18; disagreements 6, sound right 2, movement right 4
  not descending: fast 2/2 away, slower 0/5 away
  descending: fast 7/7 away, slower 4/4 away

trip-table commitment sha256 12ed71866d9f5876ae23f2635a330ea7b094d5c40b2cec3d3275540ad56b2e96
```

</details>
