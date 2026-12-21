"""Independent recount from TSV data rows, using SQL rather than event headers."""
import sqlite3
import sys
from pathlib import Path

db = sqlite3.connect(":memory:")
for table, file in (("s", "964726.tab"), ("d", "968456.tab")):
    # Use body precision only. Retain no coordinates outside transient memory.
    rows = (Path(sys.argv[1]) / file).read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(rows) if line.startswith("Event\tDate/Time"))
    labels = rows[start].split("\t")
    fields = ["Event", "Date/Time", "Latitude", "Longitude", "Spec ID", "Dive no"]
    if table == "s":
        fields.append("DDU [s]")
    indices = [labels.index(x) for x in fields]
    db.execute(f"create table {table}(e,t,x,y,id,n,duration)")
    for line in rows[start + 1:]:
        cells = line.split("\t")
        vals = [cells[i] for i in indices]
        db.execute(f"insert into {table} values(?,?,?,?,?,?,?)",
                   vals if table == "s" else vals + [None])
    db.execute(f"""create view {table}0 as
                   select e, min(t) t0, date(min(t)) day, x,y,id
                   from {table} group by e,x,y,id""")


def check(query, expected):
    value = db.execute(query).fetchall()
    if value != expected:
        raise ValueError(f"Re-check {query}: unexpected aggregate.")
    print(value)


check("""select count(*),sum(a.id=b.id),sum(a.id=b.id and a.day!=b.day
      and (a.x!=b.x or a.y!=b.y)),sum(a.day=b.day and a.x=b.x and a.y=b.y)
      from s0 a cross join d0 b""", [(132, 10, 6, 6)])
db.execute("""create view matches as select a.e s_event, b.e d_event, a.day day,
           unixepoch(a.t0)-unixepoch(b.t0) dt from s0 a join d0 b using(day,x,y)""")
check("select day,dt from matches order by day",
      [("2018-10-19", -20), ("2019-03-29", 138), ("2019-05-17", -5887),
       ("2019-06-07", 4), ("2019-06-09", 73), ("2019-06-12", 7)])
check("""select count(*),sum(exists(select 1 from s where s.e=m.s_event and s.n=d.n))
      from matches m join d on m.d_event=d.e""", [(57, 56)])
check("""select count(*), count(distinct s.n) from matches m join s on m.s_event=s.e
      join d0 on d0.e=m.d_event where m.day='2019-05-17' and s.t<d0.t0""", [(219, 7)])
check("""select k,count(*) from (select count(*) k from s where duration='30'
      group by e,t) group by k order by k""", [(1, 448), (2, 4585)])
# Separate manual reading of Guerra et al. Table 1, in minutes from midnight.
a, b = 16*60 + 24, 17*60 + 9
if min(a+408, b+384)-max(a,b) != 363:
    raise ValueError("Check attachment durations")
print("Recount passed. No outcome used.")
