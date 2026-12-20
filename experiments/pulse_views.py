"""Challenge the age interpretation independently of the movement scores (T-353)."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pulse_inputs import DEV, REPLAY, verified
from short_pulses import read, SEC, MS

# S-T18 field adults on S19A dates. Exclude the unidentified tag/date joins
# and tags lacking field support. Later F04 dates are label checks only.
ADULTS = set(DEV + REPLAY + ("114a", "119a", "090a", "091a", "091b", "097a", "100b", "133a"))
PAIRS = ["114a 114b", "119a 119b", "078a 078b 078c", "090a 090b", "091a 091b", "100a 100b"]


def linked(a, b):
    def comparable(c):
        return len(c.gaps) >= 3 and min(c.gaps[:3]) >= 15*MS and sum(c.gaps[:2]) <= 2*SEC
    edges = []
    for x in filter(comparable, a):
        for y in filter(comparable, b):
            if max(abs(u-v) for u, v in zip(x.gaps[:3], y.gaps[:3])) <= MS:
                edges.append(((y.t-x.t+SEC//2)//SEC, x, y))
    counts = Counter(z for z, _, _ in edges)
    top = counts.most_common(2)
    if not top or top[0][1] < 4 or (len(top) > 1 and top[0][1] == top[1][1]):
        print("unanchored", top)
        return
    center = top[0][0]
    matches = [(x, y) for z, x, y in edges if z == center]
    degree = Counter(c.line for pair in matches for c in pair)
    pairs = [(x, y) for x, y in matches if degree[x.line] == degree[y.line] == 1]
    print("bin", center, "in/off/unique", len(matches), len(edges)-len(matches), len(pairs),
          "largest other", top[1][1] if len(top)>1 else 0)
    print("paired flags", dict(Counter((x.short, y.short) for x, y in pairs)))
    for x, y in pairs:
        if x.short or y.short:
            errors = [abs(u-v)/MS for u, v in zip(x.gaps[:4], y.gaps[:4])]
            print("link", x.line, y.line, (y.t-x.t)/SEC, "gap errors ms", errors)
            for c in [x, y]:
                print(c.line, "wearer", c.wearer, "short", c.short, "first three range",
                      min(c.ipi[:3]), max(c.ipi[:3]))


def main(root, files):
    source, = verified(root, ["S19A"])
    calls = read(source, ADULTS.union(*[p.split() for p in PAIRS]))
    for group in PAIRS:
        for a, b in combinations(group.split(), 2):
            print(a, b, end=" ")
            linked(calls[a], calls[b])
    for tag in sorted(ADULTS):
        focal = [x for x in calls[tag] if x.wearer]
        print(tag, "role 1", dict(Counter(x.short for x in focal)), [x.line for x in focal if x.short])
    for file in files:
        selected = {int(s[2]) for s in map(str.split, file.read_text(encoding="utf-8-sig").splitlines())
                    if s[:1] == ["case"] and s[1] != "tag" and s[4] == "1"}
        audit = Counter()
        for tag in DEV + REPLAY:
            for c in calls[tag]:
                if c.line in selected:
                    later = [v for v in c.ipi[3:] if 1 <= v <= 5]
                    label = "unavailable" if not later else "crosses" if max(later) >= 2 else "stays short"
                    audit[label] += 1
                    if label == "crosses":
                        print("crosses", tag, c.line, len(later), max(later))
        if sum(audit.values()) != len(selected):
            raise ValueError("Unmatched row")
        print(file.name, "later fields", dict(audit))


if __name__ == "__main__":
    main(Path(sys.argv[1]), list(map(Path, sys.argv[2:])))
