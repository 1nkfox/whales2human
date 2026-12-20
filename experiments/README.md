# Reproduce the findings

Run from the root of a clone with **Python 3.11 or newer**. We used Python 3.12.4. Keep source material outside the checkout. The commands below use the original researchers' files or small summaries of our own decisions. The [source ledger](../SOURCES.md) identifies which is which.

## Start with one file

This reproduces the Dominica part of [W01](../discoveries/closing.md) and [F03](../theories/failed/one-click-left.md) from [Sharma et al.](../SOURCES.md#s01-dominica-dialogues). It needs no model, account or third-party Python package.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S01"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
python3 -I experiments/closing.py --dominica "$D/S01/sperm-whale-dialogues.csv"
```

Expect **115 eligible**, 41 without a forecast, **71/74** correct within two clicks. With close same-date comparisons, the result is 52/54 versus 32.67 expected. The exact one-click forecast gives 34/54 versus 7.83. Compare the [Pacific reversal](../theories/failed/one-click-left.md).

## Other recordings

Keep `D` set as above. Make a folder for each archive you choose. Pass one or more options to [closing.py](closing.py). For the CSV files it checks SHA-256 before reading. Preserve the original bytes and line endings.

| Option | File or directory under `$D` | Expected within two | Matched vs expected |
| --- | --- | ---: | ---: |
| `--pacific` | [S02](../SOURCES.md#s02-pacific-codas) `S02/pacific_coda_data.csv` | 268/285 | 123/129 vs 105.17 |
| `--galapagos` | [S03](../SOURCES.md#s03-galapagos-codas) `S03/codasp.galapagos.20260423.csv` | 10/13 | No matches |
| `--may` | [S04](../SOURCES.md#s04-may-recordings) `S04/` with the worksheets below | 4/4 | 2/2 vs 0 |
| `--birth` | [S05](../SOURCES.md#s05-birth-encounter) `S05/Haifa_annotations.csv` | 79/84 | 72/76 vs 42.17 |

Example after downloading the [main Pacific CSV](https://osf.io/download/9hwmj/?version=2) from the credited archive and placing it in `$D/S02`.

```sh
python3 -I experiments/closing.py --pacific "$D/S02/pacific_coda_data.csv"
```

For the optional May replay, use `xlrd==2.0.2` in a virtual environment. The first worksheet gives click arrival times from column five onward. The 27 files follow the pattern `sw140a_Coda_2.xls`.

- `sw140a` numbers 2, 3, 15, 16
- `sw140b` numbers 7, 8, 11, 12, 13, 14, 25, 27, 28, 30, 31, 33, 36, 38
- `sw143a` numbers 1 through 9

We omit `sw140b` numbers 19, 21 and 26 as overlapping views. The [input checksums](inputs.sha256) are relative to `$D` and cover all 27 spreadsheets, the five source CSVs and the 12 W02 tag files. They identify the launch inputs. The scripts do not fetch or execute source code.

To compare checksums for the files you have, run this from the checkout on macOS or Linux. Change the source prefix to the collection you are checking.

```sh
grep '  S04/' experiments/inputs.sha256 | (cd "$D" && shasum -a 256 -c -)
```

## Which recordings count

The [Dominica dialogue file](../SOURCES.md#s01-dominica-dialogues) has 13 dates. Its development dates are 2014-04-16, 2014-04-24, 2014-04-29, 2015-03-02, 2015-03-19, 2015-03-26 and 2015-03-31. The six remaining dates from 2015-04-01 onward have already been scored. [F04](../theories/failed/dive-state.md) preserves the result. They cannot provide another unseen test. Do not select settings on them.

One event can appear on multiple tags. W01 keeps the first view of equal-length Dominica or May sequences whose gaps differ by less than 2 ms on different recorders that day. A study assigning calls to wearers must instead exclude disputed credits. Never count multiple views as independent evidence. The dialogue table is a partial annotation. An empty interval cannot establish silence.

## Dive forecasts

[W02](../discoveries/dive.md) has two levels of reproduction.

```sh
python3 -I experiments/dive.py
```

The [45 derived events](dive-events.csv) have source row locators and three binary decisions. `fast` means the fifth click arrived under half a second from the first. `descending` means prior downward speed reached 0.9 m/s. `away` means at least 20 minutes to the next sustained visit to the top 10 m. This script recomputes **42 sound hits, 43 movement hits and 26.24 expected**. It counts every possible reassignment of fast labels within a tag and compares whole dates separately.

For the original sensor replay, download the 12 processed `prh10.mat` files listed under S06 in [inputs.sha256](inputs.sha256) from [Jacobs et al.](../SOURCES.md#s06-depth-and-posture). Put them in `$D/S06`. Together they occupy about 577 MB. Install NumPy and SciPy in an isolated environment. The example also installs the optional May reader.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy scipy xlrd==2.0.2
.venv/bin/python -I experiments/dive.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
.venv/bin/python -I experiments/closing.py --may "$D/S04"
```

We ran the pressure replay with NumPy 2.4.6 and SciPy 1.15.3. It reconstructs the three decisions on all 45 original rows. It replaces the first pressure sample, stops before possible tag release, and requires complete coverage. This run keeps the sample fixed. It cannot test the original caller assignments or independently reselect the excursions. The medians in the report come from the original continuous-time analysis.

## Paired starts

```sh
python3 -I experiments/paired_starts.py
```

[W03](../discoveries/paired-starts.md) uses [19 derived opportunities](paired-starts.csv). The `earlier` and `later` columns refer to source row numbers or local reconstructed May tracks. `lag_ms` is the delay from the earlier to the later start. `margin_ms` subtracts the earlier voice's first gap from that delay. `both_split` records whether both new calls met the split-five definition.

The script rotates outcomes cyclically within each recording, preserving their order. Expect **3/4 versus 0/15**, a mean of 0.98 among the four under rotation, and **3/8** at 300 ms. The rotation replay takes the acoustic analysis as input. A new interpretation of the tracks should preserve the original scoring alongside the proposed change.

## Fourth click

[W04](../discoveries/fourth-click.md) comes with [counts by source and day](fourth-by-day.csv). Each row records the number of sharp and mild openings, the number in each group reaching seven, the matched subset and its reference. The reference is stored in sixths because a case can have one, two or three comparison calls. Divide the sum of `expected_sixths` by six.

```sh
python3 -I experiments/fourth.py
```

The four Caribbean groups give **51/107 versus 34/1,293**, with **48/99 versus 12 expected** after matching. The summary replay does not regenerate the original pairings or the reassignment of clicks hidden by overlap. Use [the selection rules](../discoveries/fourth-click.md) and [sources](../SOURCES.md) to challenge those steps.

## Four-buoy arrival order

[F01 · December 29](../theories/failed/s09-arrival-order.md) asks whether two particular marks could represent a cue and an acoustic response. Read the [selection history](s09-order-reversal-plan.md) before interpreting the checks. The [replay](s09_order_reversal.py) uses Python 3.11+ with NumPy and SciPy. We tested Python 3.12.10, NumPy 2.5.5 and SciPy 1.18.1. Run the synthetic test without recordings.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D"
python3 -m venv "$D/s09-env"
P="$D/s09-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
"$P" -I experiments/s09_order_reversal.py --self-test
```

Expect `PASS synthetic four-buoy triangle inequality and sign reversal`.

### Extract the published slice

Use [S09, Jörg Rychen and colleagues, WhaleSonic](../SOURCES.md#s09-whalesonic), ETH Zürich, 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [archive edition 0.5](https://doi.org/10.3929/ethz-b-000722140), HDF5 format 1.1. The original recording starts at 17:12:53 UTC on 29 December 2023. Take samples [48,000,000, 60,000,000) at 100 kHz, giving 120 s from 17:20:53 UTC. Preserve float32 pressure in pascals in row order Tetra-A, Tetra-B, Tetra-C, Tetra-Top. Use the 1 Hz tracks at seconds 480 through 600 inclusive for interpolation and the 17:27:49 sound-speed cast. Keep all source files, including navigation data, private and outside the checkout.

The following optional extraction uses h5py to read selected datasets directly from the [ETH archive file](https://libdrive.ethz.ch/public.php/dav/files/teraP2NGnZWWSAi/Recordings/2023-12-29--17-12-53--01-55-12.hdf5). It checks HTTP 206, byte ranges, sizes and ETag, caps transfer at 1.5 GiB, and lets HDF5 verify chunk checksums. Allow about 2.5 GiB free. Use an absent output directory. Keep the key order and fixed-width Unicode timestamps to reproduce the hashes. No downloaded code or pickled objects are needed.

```sh
"$P" -m pip install h5py==3.16.0
"$P" -I - "$D/S09" <<'PY'
import io, sys, tempfile
from pathlib import Path
from urllib.request import Request, urlopen
import h5py
import numpy as np

url = ("https://libdrive.ethz.ch/public.php/dav/files/teraP2NGnZWWSAi/"
       "Recordings/2023-12-29--17-12-53--01-55-12.hdf5")
etag = '"0bec7fd4992cfac22512ecd5b78ae64c"'
size, block = 28211313439, 1 << 20
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=False)

class Ranges(io.RawIOBase):
    def __init__(self, cache):
        self.cache, self.pos, self.requests = Path(cache), 0, 0

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        self.pos = (0, self.pos, size)[whence] + offset
        if not 0 <= self.pos <= size:
            raise ValueError("Seek outside archive")
        return self.pos

    def readinto(self, buf):
        done = 0
        while done < len(buf) and self.pos < size:
            start = self.pos // block * block
            end = min(start + block, size) - 1
            path = self.cache / str(start)
            if not path.exists():
                self.requests += 1
                if self.requests > 1536:
                    raise IOError("Transfer limit exceeded")
                req = Request(url, headers={"Range": f"bytes={start}-{end}",
                              "If-Match": etag, "Accept-Encoding": "identity"})
                with urlopen(req, timeout=90) as r:
                    if (r.status != 206 or r.headers.get("ETag") != etag or
                        r.headers.get("Content-Range") != f"bytes {start}-{end}/{size}"):
                        raise IOError("Unexpected version or range")
                    data = r.read(end - start + 2)
                    if len(data) != end - start + 1:
                        raise IOError("Wrong byte count")
                    path.write_bytes(data)
            n = min(len(buf) - done, end + 1 - self.pos)
            with path.open("rb") as f:
                f.seek(self.pos - start)
                buf[done:done+n] = f.read(n)
            self.pos += n
            done += n
        return done

with tempfile.TemporaryDirectory() as tmp, h5py.File(Ranges(tmp), "r") as f:
    cast = f["depth_profiles/2023-12-29--17-27-49"]
    keys = ("depth", "sound_velocity", "temperature", "salinity", "z")
    np.savez(out / "sound_speed.npz", **{k: cast[k][:] for k in keys})
    for b in "ABCD":
        rec = f[f"recorders/Rec-{b}"]
        tr = rec["track"]
        values = {k: tr[k][:] for k in ("x","y","z","lat","lon","tide","depth")}
        values["time"] = tr["time"].asstr()[:].astype("<U19")
        np.savez(out / f"Rec-{b}_track_fixed.npz", **values)
        audio = np.empty((4, 12000000), dtype="<f4")
        for i, ch in enumerate(("Tetra-A","Tetra-B","Tetra-C","Tetra-Top")):
            audio[i] = rec["channels"][ch][48000000:60000000]
        np.save(out / f"Rec-{b}_480_600.npy", audio, allow_pickle=False)
PY
```

### Replay and expected results

```sh
"$P" -I experiments/s09_order_reversal.py --inputs-dir "$D/S09"
```

The default input directory is `$HOME/whales2human-inputs/S09`. The script verifies SHA-256 for all four audio arrays, four fixed-width navigation archives and one cast before analysis. It recomputes every detection. Stop and check the source version and extraction if any digest differs.

- All four elements at A give negative N minus E. All twelve at B, C and D give positive differences. The pooled differences are **−214.78, +98.15, +96.84 and +521.89 ms**.
- The nominal 0.50 m geometry yields zero triples. The exploratory 0.40 m side produces 342 predictions inside D coverage, 114 joint matches, 111 distinct D peaks and 108 distinct peaks after ambiguous windows are excluded. Corresponding means under 199 shifts are 25.99, 25.48 and 25.00.
- Two of eight close combinations reverse order with a 20 ms guard. Omission errors for the chosen marks reach 4.362 ms. The normalized surface check agrees within 0.5 ms at three buoys for E and none for N. The conditional inference depends on which arrivals were marked.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).
