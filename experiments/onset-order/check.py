"""Reconstruct pairs with SQL and compare every scored forecast to --details."""
import csv
import sqlite3
import sys
from decimal import Decimal
from itertools import accumulate
from statistics import mean

# Use only after score.py has checked both releases.
query = """
WITH candidate AS (
  SELECT b.id b, min(a.id) a
  FROM calls b JOIN calls a ON b.rec=a.rec AND b.id<>a.id
    AND abs(a.t-b.t)<=2500000 AND a.t<=b.t+b.p+b.q
  GROUP BY b.id HAVING count(*)=1
)
SELECT b.rec, a.id, b.id, iif(a.t>b.t,1,-1) s,
       2*b.r-b.p-b.q residual
FROM candidate c JOIN calls b ON c.b=b.id JOIN calls a ON c.a=a.id
WHERE a.role<>b.role AND abs(a.t-b.t)>=100000
  AND b.t+b.p+b.q-a.t>=500000
  AND min(b.p,b.q)>=300000 AND max(b.p,b.q)<=3000000
  AND 5*max(b.p,b.q)<=6*min(b.p,b.q) AND b.r<=5000000
  AND NOT EXISTS (
    SELECT 1 FROM marks m WHERE m.rec=b.rec AND (
      (m.t<=b.t+b.p+b.q AND (
        (m.id<>a.id AND abs(m.t-a.t)<=20000) OR
        (m.id<>b.id AND min(abs(m.t-b.t),abs(m.t-b.t-b.p),
                            abs(m.t-b.t-b.p-b.q))<=20000)
      )) OR (m.id<>b.id AND abs(m.t-b.t-b.p-b.q-b.r)<=20000)
    )
  )
"""


def check(path, tags, detail):
    db = sqlite3.connect(":memory:")
    db.executescript("""
      CREATE TABLE calls(rec, id INTEGER PRIMARY KEY, role, t, p, q, r);
      CREATE TABLE marks(rec, id, t);
      CREATE INDEX bytime ON marks(rec,t);
    """)
    with open(path, newline="", encoding="utf-8-sig") as raw:
        for i, row in enumerate(csv.DictReader(raw), 2):
            rec = row["REC"]
            if rec[2:6] not in tags:
                continue
            fields = ["TsTo", *(f"ICI{n}" for n in range(1, int(row["nClicks"])))]
            v = [round(Decimal(row[k])*10**7) for k in fields]
            db.execute("INSERT INTO calls VALUES(?,?,?,?,?,?,?)",
                       [rec, i, row["Whale"], *(v+[None]*3)[:4]])
            db.executemany("INSERT INTO marks VALUES(?,?,?)",
                           ((rec, i, t) for t in accumulate(v)))
    expected = {}
    for line in detail:
        if line.startswith("sw") and line[2:6] in tags:
            rec, a, b, s, p, q, status, *out = line.split()
            if status == "ok":
                expected[rec, int(a), int(b), int(s)] = tuple(map(float, out[-2:]))
    errors = {}
    for rec, a, b, s, d in db.execute(query):
        base, order = abs(d)/20000, abs(d-s*100000)/20000
        loss, gain = expected.pop((rec, a, b, s))
        assert abs(loss-order) < 1e-8 and abs(gain-base+order) < 1e-8
        errors.setdefault(rec[2:6], []).append((base, order, s*d > 0))
    assert not expected
    print(len(errors), "dates,", sum(map(len, errors.values())), "verified")
    for k in range(3):
        print(["M", "order", "fraction toward (equal dates)"][k],
              mean(mean(row[k] for row in day) for day in errors.values()))


if __name__ == "__main__":
    with open(sys.argv[3]) as stream:
        lines = stream.readlines()
    check(sys.argv[1], "106a 114b 119b 061b 078a 085a 090a".split(), lines)
    check(sys.argv[2], ["103a"], lines)
