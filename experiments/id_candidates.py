"""Set-valued pulse matches. Run once per sample as in id-candidates.md."""
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from decimal import Decimal
from hashlib import sha256
from io import StringIO
from pathlib import Path
import runpy
from statistics import median, mean
import sys


def deployments(root):
    tool = runpy.run_path(str(Path(__file__).with_name("shortlist.py")))
    names, tracks, _, info = tool["select"](root)
    print(info)
    for tag in sorted(tracks):
        if len(tracks[tag]) < 128:
            continue
        pools = defaultdict(list)
        for t, values in tracks.items():
            if tag[2:5] != t[2:5] and len(values) >= 16:
                pools[names[t]].append(median(values))
        yield tag, names[tag], median(tracks[tag][:16]), pools, Decimal("0.10")


def clips():
    source = Path(sys.argv[3])
    assert sha256(source.read_bytes()).hexdigest() == (
        "fc08fe9500aa6a4cb396340703cd7e09c65844794589035b309c1663a47b5e5e")
    with redirect_stdout(StringIO()):
        p = runpy.run_path(str(source))
    y, days, peak, keep = (p[k] for k in ("y", "days", "peak", "keep"))
    assert keep.sum() == 190
    for i, use in enumerate(keep):
        if use:
            pools = defaultdict(list)
            for a, b in zip(y[days != days[i]], peak[days != days[i]]):
                pools[a].append(int(b))
            yield str(p["g"]["idx"][i]), str(y[i]), int(peak[i]), pools, 4.41


def stats(values):
    return [mean(col) for col in zip(*values)]


def report(rows, primary):
    by_id = defaultdict(list)
    size, natural, removed = Counter(), Counter(), Counter()
    for key, target, query, pools, radius in rows:
        accepted = {a for a, xs in pools.items() if abs(median(xs)-query) <= radius}
        k, n = len(accepted), len(pools)
        if target not in pools:
            natural[k] += 1
            print("absent", key, n, k)
            continue
        size[k] += 1
        removed[len(accepted-{target})] += 1
        count = len(pools[target])
        larger = sum(len(v) > count for v in pools.values())
        tied = sum(len(v) == count for v in pools.values())
        frequent = min(1., max(0., (k-larger)/tied))
        hit = target in accepted
        by_id[target].append((int(hit), 1-k/n if k else 0., frequent,
                              k/n, int(k > 0 and not hit)))
        print("known", key, target, n, k, int(hit))
    print("known sizes", size, "natural", natural, "removed", removed)
    if primary:
        assert sum(size.values()) == 6 and len(by_id) == 3 and sum(natural.values()) == 6
    else:
        assert sum(size.values()) == 190 and len(by_id) == 4
    means = {a: stats(v) for a, v in by_id.items()}
    for a in sorted(means):
        print("name", a, len(by_id[a]), means[a])
    for omit in [None]+sorted(means):
        row = stats(v for a, v in means.items() if a != omit)
        inclusion, saving, frequent, uniform, _ = row
        print("omit", omit, row, inclusion >= .90 and saving >= .50
              and inclusion > max(frequent, uniform))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        report(deployments(Path(sys.argv[1])), True)
    elif len(sys.argv) == 4:
        report(clips(), False)
    else:
        raise SystemExit("Pass input directory, optionally followed by waveform and pulse scripts")
