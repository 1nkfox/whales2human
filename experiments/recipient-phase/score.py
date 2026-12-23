"""Signal-aligned retrospective versus prefix-only S06 phase audit."""
import csv, datetime as dt, hashlib, math, pathlib, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "behaviour-labels"
sys.path.insert(0, str(HERE))
import labels


def main(folder, retag):
    folder, retag = Path(folder), Path(retag)
    if hashlib.sha256(retag.read_bytes()).hexdigest() != "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856":
        raise ValueError("retag.csv SHA-256 does not match the pinned S19A input")
    bounds = labels.TAGS
    full_by_tag = {}
    raw_by_tag = {}
    prefix_by_cut = {}
    available = {p.name for p in folder.glob("*.mat")}
    counts = Counter()
    rows = []
    with retag.open(newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            try:
                focal = float(r["Focal"])
            except (TypeError, ValueError):
                continue
            if focal != 0:
                continue
            counts["focal0"] += 1
            year = int(r["Date"][-4:])
            doy = int(r["Tag"][2:5])
            date = dt.date(year, 1, 1) + dt.timedelta(days=doy - 1)
            key = "sw" + str(year)[-2:] + "_" + r["Tag"][2:]
            if key not in bounds or not any(n.startswith(key) for n in available):
                counts["no_sensor"] += 1
                continue
            t = float(r["TsTo"])
            if not math.isfinite(t):
                counts["nonfinite"] += 1
                continue
            meta = bounds[key]
            on, off = int(meta["on_whale_s"]), int(meta["off_whale_s"])
            if t < on:
                counts["before_on_whale"] += 1
                continue
            if t >= off:
                counts["at_after_off_whale"] += 1
                continue
            k = math.floor(t - on)
            if k < 1:
                counts["k_lt_1"] += 1
                continue
            if key not in full_by_tag:
                raw_by_tag[key] = labels.read(folder, key)
                raw, fs = raw_by_tag[key]
                full_by_tag[key] = labels.method_a(labels.clean(key, raw, fs))["phase"]
            full = full_by_tag[key]
            if k >= len(full):
                counts["unavailable"] += 1
                continue
            q = math.floor(t)
            cache_key = (key, q)
            if cache_key not in prefix_by_cut:
                raw, fs = raw_by_tag[key]
                prefix_by_cut[cache_key] = labels.method_a(labels.clean(key, raw, fs, until=q))["phase"]
            prefix = prefix_by_cut[cache_key]
            if len(prefix) != k:
                counts["unavailable"] += 1
                continue
            a, b = labels.PHASE[int(full[k - 1])], labels.PHASE[int(prefix[k - 1])]
            counts["eligible"] += 1
            rows.append((date, key, a, b))
    if rows:
        dates = sorted({r[0] for r in rows})
        # Join adjacent observed deployment dates at gaps of at most three days.
        enc, last, group = {}, None, 0
        for d in dates:
            if last is None or (d - last).days > 3:
                group += 1
            enc[d] = group
            last = d
        by_date, by_enc = defaultdict(list), defaultdict(list)
        transitions = Counter()
        for date, _, full, prefix in rows:
            transitions[full, prefix] += 1
            by_date[date].append(full != prefix)
            by_enc[enc[date]].append(full != prefix)
        mismatches = sum(transitions[a, b] for a in labels.PHASE for b in labels.PHASE if a != b)
        print("focal0", counts["focal0"], "eligible", len(rows), "dates", len(by_date), "encounters", len(by_enc))
        print("mismatches", mismatches, "rate", f"{mismatches/len(rows):.6f}")
        print("equal_date_rate", f"{sum(map(lambda x: sum(x)/len(x), by_date.values()))/len(by_date):.6f}")
        print("event_pool_within_encounter_then_equal_encounters", f"{sum(map(lambda x: sum(x)/len(x), by_enc.values()))/len(by_enc):.6f}")
        print("transitions full_rows_then_prefix_columns")
        print("full\\prefix", *labels.PHASE)
        for a in labels.PHASE:
            print(a, *(transitions[a, b] for b in labels.PHASE))
        print("date_mismatches", "; ".join(f"{d}:{sum(v)}/{len(v)}" for d, v in sorted(by_date.items())))
        print("encounter_mismatches", "; ".join(f"{e}:{sum(v)}/{len(v)}" for e, v in sorted(by_enc.items())))
    print("exclusions", " ".join(f"{k}={v}" for k, v in sorted(counts.items())))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: python -I experiments/recipient-phase/score.py S06_FOLDER RETAG_CSV")
    main(sys.argv[1], sys.argv[2])
