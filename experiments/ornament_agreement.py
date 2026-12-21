"""Agreement of S01 ornament indicators across candidate views of a call."""
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from csv import DictReader
from decimal import Decimal
from hashlib import sha256
from io import StringIO
from itertools import accumulate, combinations, pairwise
from pathlib import Path
import json
import sys


def labels(raw):
    # This pinned file has exactly four chunks of one-byte 0/1 literals.
    assert len(raw) == 7694 and raw[:5] == bytes.fromhex("80035d7100")
    i = 5
    bits = []
    for n in (1000, 1000, 1000, 840):
        end = i + 2*n + 1
        assert raw[i] == 40 and raw[end] == 101 and raw[i+1:end:2] == b"K"*n
        bits.extend(raw[i+2:end:2])
        i = end+1
    assert raw[i:] == b"." and set(bits) == {0, 1}
    return bits


def read(csv, mask):
    raw, b = csv.read_bytes(), mask.read_bytes()
    assert sha256(raw).hexdigest() == "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
    assert sha256(b).hexdigest() == "8e37ba3e6ee9938286cc255be0a5fd07067fd8aa4b0393c8978e9968c1655f1d"
    source = list(DictReader(StringIO(raw.decode())))
    times = defaultdict(list)
    for i, row in enumerate(source):
        t = Decimal(row["TsTo"]) * 10**6
        assert t == int(t)
        times[row["REC"][2:6]].append(i)
    assert len(source) == 3840
    return source, labels(b), times


def starts(source, ids):
    t = [int(Decimal(source[i]["TsTo"])*10**6) for i in ids]
    assert t == sorted(t)
    return t


def windows(t, n):
    for i in range(len(t)-n+1):
        if all(0 < y-x < 12_000_000 for x, y in pairwise(t[i:i+n])):
            yield t[i+1]-t[i], i


def isolated(t, i, r):
    return ((i == 0 or t[i]-t[i-1] > r) and
            (i+1 == len(t) or t[i+1]-t[i] > r))


def match(a, b, n, r):
    """Integer microseconds. The matching pass uses only starts on two tags."""
    right = sorted(windows(b, n))
    gaps = [g for g, j in right]
    pairs = []
    left_mates, right_mates = defaultdict(set), defaultdict(set)
    for gap, i in windows(a, n):
        for _, j in right[bisect_left(gaps, gap-r):bisect_right(gaps, gap+r)]:
            delta = [a[i+k]-b[j+k] for k in range(n)]
            if max(delta)-min(delta) > r:
                continue
            pairs.append((i, j, delta))
            for k in range(n):
                left_mates[i+k].add(j+k)
                right_mates[j+k].add(i+k)
    links = defaultdict(list)
    retained = 0
    for i, j, delta in pairs:
        if not all(len(left_mates[i+k]) == len(right_mates[j+k]) == 1
                   and isolated(a, i+k, r) and isolated(b, j+k, r) for k in range(n)):
            continue
        retained += 1
        for k in range(n):
            other = delta[:k] + delta[k+1:]
            # Absolute held-out residual, doubled to keep integer units.
            links[i+k, j+k].append(abs(2*delta[k]-max(other)-min(other)))
    return links, len(pairs), retained


def train(row):
    gaps = [Decimal(row[f"ICI{k}"])*10**12 for k in range(1, 29)]
    m = int(row["nClicks"])-1
    assert 1 <= m <= len(gaps)
    assert all(v > 0 and v == int(v) for v in gaps[:m]) and not any(gaps[m:])
    return tuple(accumulate(map(int, gaps[:m]), initial=0))


def align(x, y, error):
    """All ordered alignments anchored on the first click, in picoseconds."""
    if len(x) > len(y):
        x, y = y, x
    possible = set()
    for chosen in combinations(range(1, len(y)), len(x)-1):
        if all(abs(t-y[i]) <= error for t, i in zip(x[1:], chosen, strict=True)):
            possible.add(chosen[-1] == len(y)-1)
    return possible


def counts(pairs, bits):
    c = Counter((bits[i], bits[j]) for i, j in pairs)
    return [c[0, 0], c[0, 1], c[1, 0], c[1, 1]]


def components(pairs, bits):
    adj = defaultdict(set)
    for i, j in pairs:
        adj[i].add(j)
        adj[j].add(i)
    remaining = set(adj)
    classes = Counter()
    while remaining:
        group = set()
        todo = {remaining.pop()}
        while todo:
            u = todo.pop()
            group.add(u)
            todo.update(adj[u] - group)
        remaining.difference_update(group)
        classes[len(group), sum(bits[i] for i in group)] += 1
    single = [(i, j) for i, j in pairs if len(adj[i]) == len(adj[j]) == 1]
    return dict(sizes=sorted((n, k, v) for (n, k), v in classes.items()),
                no_reuse=counts(single, bits))


def neighbors(source, tags, same):
    """Earlier or later proximal call is one click shorter, within ten seconds."""
    result = {}
    for ids in tags.values():
        sub = defaultdict(list)
        for i in ids:
            sub[source[i]["Whale"] if same else "all"].append(i)
        for seq in sub.values():
            t = starts(source, seq)
            for k, i in enumerate(seq):
                nearby = [seq[j] for j in (k-1, k+1)
                          if 0 <= j < len(seq) and abs(t[j]-t[k]) <= 10_000_000]
                result[i] = int(any(int(source[i]["nClicks"]) == int(source[j]["nClicks"])+1
                                    for j in nearby))
    return result


def describe(source, bits, tags, pairs):
    trains = {i: train(source[i]) for p in pairs for i in p}
    same, unequal = [], []
    for i, j in pairs:
        (same if len(trains[i]) == len(trains[j]) else unequal).append((i, j))
    result = dict(links=counts(pairs, bits), same=counts(same, bits), unequal=counts(unequal, bits))
    for us in (500, 1000, 2000, 5000):
        exact = [(i, j) for i, j in same if align(trains[i], trains[j], us*10**6)]
        short = {(i, j): align(trains[i], trains[j], us*10**6) for i, j in unequal}
        result[str(us)] = dict(equal=counts(exact, bits),
                          shorter=counts((p for p, s in short.items() if s), bits),
                          interior_only=counts((p for p, s in short.items() if s == {True}), bits),
                          prefix=counts(((i, j) for i, j in unequal
                                         if all(abs(u-v) <= us*10**6
                                                for u, v in zip(trains[i], trains[j]))), bits))
    for bound in (2000, 10000):
        for fn in (min, max):
            selected = [k for k, errors in pairs.items() if fn(errors) <= 2*bound]
            result[f"{fn.__name__}_{bound}"] = counts(selected, bits)
    for same_role in (True, False):
        flags = neighbors(source, tags, same_role)
        disputed = [(i, j) if bits[i] else (j, i) for i, j in pairs if bits[i] != bits[j]]
        result[f"context_same_{same_role}"] = dict(
            focal_equal=counts(((i, j) for i, j in disputed if len(trains[i]) == len(trains[j])), flags),
            focal_unequal=counts(((i, j) for i, j in disputed if len(trains[i]) != len(trains[j])), flags),
            flagged_longer=sum(len(trains[i]) > len(trains[j]) for i, j in disputed))
    return result


def run(source, bits, tags, n, r, decoy=False):
    by_tag = {}
    pairs = {}
    clocks = {k: starts(source, ids) for k, ids in tags.items()}
    for a, b in combinations(sorted(tags), 2):
        if (a[:3] != b[:3]) != decoy:
            continue
        links, raw, retained = match(clocks[a], clocks[b], n, r)
        matches = {(tags[a][i], tags[b][j]): e for (i, j), e in links.items()}
        by_tag[a+"-"+b] = [raw, retained, counts(matches, bits)]
        pairs.update(matches)
    return dict(n=n, r=r, decoy=decoy, compared=len(by_tag),
                raw=sum(v[0] for v in by_tag.values()), retained=sum(v[1] for v in by_tag.values()),
                tags=by_tag if not decoy else {k: v for k, v in by_tag.items() if v[0]},
                **components(pairs, bits), **describe(source, bits, tags, pairs))


def test():
    assert align((0, 3, 5), (0, 3, 4, 5), 0) == {True}
    assert align((0, 3, 4), (0, 3, 4, 5), 0) == {False}
    assert align((0, 3, 4), (0, 3, 4, 5), 1) == {True, False}
    assert align((0, 3, 4), (0, 3, 7), 1) == set()
    v = [0, 301, 810, 1900, 3005]
    w = [t+100 for t in v]
    assert len(match(v, w, 5, 20)[0]) == 5
    assert not match(v, w+[t+10000 for t in w], 5, 20)[0]
    assert not match(v+[3025], w, 5, 20)[0]
    assert match(v, w[:-1]+[w[-1]+20], 5, 20)[0][4, 4] == [40]
    assert not match(v, w[:-1]+[w[-1]+21], 5, 20)[0]
    assert components([(0, 1), (0, 2)], [1, 0, 1])["sizes"] == [(3, 2, 1)]
    print("Shift, ambiguity, omission, isolation, components and click alignment checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Require assertions")
    if sys.argv[1:] == ["--test"]:
        test()
    else:
        source, bits, tags = read(*map(Path, sys.argv[1:]))
        for n, r in [(5, 20000), (5, 5000), (5, 50000), (7, 20000)]:
            print(json.dumps(run(source, bits, tags, n, r)))
        print(json.dumps(run(source, bits, tags, 5, 20000, True)))
