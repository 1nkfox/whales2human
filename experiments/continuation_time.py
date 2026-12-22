"""Forecast marked waits after a prefix. All chronology uses integer ticks."""
from collections import Counter, defaultdict
from csv import DictReader
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import sys
from typing import NamedTuple

import numpy as np


DEV = '106a 114b 119b 061b 078a 085a 090b'.split()
LATER = '091b 097a 100b 115b 133b 134a 103a'.split()
OTHER = dict(zip('106a 119b 078a 090b 091b 100b 133b'.split(),
                 '106b 119a 078c 090a 091a 100a 133a'.split(),strict=True))
S19A = '17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856'
S01 = '1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2'
SEC = 10**22
LIMIT = SEC*3//5
H = 1.5


def read(path,digest):
    if not __debug__ or path.is_symlink() or not path.is_file() or path.stat().st_size>16_000_000:
        raise ValueError('Check data and interpreter options')
    blob = path.read_bytes()
    if sha256(blob).hexdigest()!=digest:
        raise ValueError('Check release')
    return DictReader(blob.decode().splitlines())


def ticks(s):
    v = Decimal(s)*SEC
    assert int(v)==v
    return int(v)


class Mark(NamedTuple):
    i: int
    tag: str
    rec: str
    role: int
    t: int
    typ: str
    n: int
    gaps: tuple

    @property
    def history(self):
        return self.gaps[:self.n-1]

    @property
    def end(self):
        return self.t+sum(self.history)

    def duplicate(self,other):
        return self.n==other.n and all(abs(x-y)*500<SEC for x,y in zip(self.history,other.history))

    def truncated(self,deadline):
        # Red-team only. Keep the historical type while varying the putative end.
        if self.end<=deadline:
            return self
        t = self.t
        for j,g in enumerate(self.history):
            t += g
            if t>deadline:
                return self._replace(n=j+1,gaps=self.gaps[:j])
        raise AssertionError('End beyond last gap')


def data(root):
    recs = defaultdict(set)
    for r in read(root/'S01/sperm-whale-dialogues.csv',S01):
        recs[r['REC'][2:6],ticks(r['TsTo'])].add(r['REC'])
    restored = Counter()
    wearers = defaultdict(set)
    series = defaultdict(list)
    for i,r in enumerate(read(root/'S19A/retagged.csv',S19A),2):
        tag,rec,role = r['Tag'][2:],r['REC'],int(r['Whale'])
        assert (r['Focal']=='1.0')==(role==1)
        if role==1 and r['IDN']!='9999':
            wearers[tag[:3]].add(r['IDN'])
        t,n = ticks(r['TsTo']),int(r['nClicks'])
        if rec=='sw061b00':
            rec, = recs[tag,t]
            restored[rec] += 1
        gaps = tuple(ticks(r[f'ICI{j}']) for j in range(1,41))
        # History and mark reconstruction use different conventions for malformed rows.
        series[tag,rec].append(Mark(i,tag,rec,role,t,r['guy_coda_type'],n,gaps))
    assert sorted(restored.values())==[40,74,724]
    return series,wearers


class Pair(NamedTuple):
    b: Mark
    a: Mark
    older: Mark | None
    target: Mark


def eligible(before,current):
    prev = [r for r in before if r.role==current.role]
    boundary = current.t-SEC//2
    if not prev or not 0<current.t-prev[-1].t<=15*SEC:
        return 'prior',None
    b = prev[-1]
    if any(v.end>boundary for v in prev):
        return 'unfinished',None
    bank = [r for r in before if r.role!=b.role and r.typ==b.typ
            and r.t>=b.t and r.end<=boundary]
    if not bank:
        return 'cue',None
    key = lambda r:(r.end,r.i)
    a = max(bank,key=key)
    if a.duplicate(b):
        return 'duplicate',None
    other = [r for r in before if r.role==a.role and r.typ==a.typ
             and 0<b.t-r.t<=60*SEC and r.end<=b.t-SEC//2]
    return 'kept', Pair(b,a,max(other,key=key,default=None),current)


def identity(e):
    if e:
        return e.b.i,e.a.i,e.older.i if e.older else None


def build(root):
    series,names = data(root)
    groups = defaultdict(list)
    flags = defaultdict(Counter)
    changes = []
    for (tag,rec),calls in series.items():
        past = []
        for u in sorted(calls,key=lambda v:(v.t,v.i)):
            why,e = eligible(past,u)
            flags[tag][why] += 1
            if e:
                groups[tag].append(e)
            # Reconstruct the visible past without using a future end as a veto.
            if any(r.end>u.t for r in past):
                clipped = [r.truncated(u.t) for r in past]
                _,other = eligible(clipped,u)
                if identity(e)!=identity(other):
                    changes.append((tag,u.i,identity(e),identity(other)))
            past.append(u)
    panels = []
    for alt in (False,True):
        swap = lambda seq:[OTHER.get(t,t) if alt else t for t in seq]
        dev = swap(DEV)
        for k,tags in enumerate((dev,swap(LATER))):
            label = ('alt-' if alt else '')+('later' if k else 'earlier')
            stages = sum((flags[t] for t in tags),Counter())
            count = [len(groups[t]) for t in tags]
            print(label,tags,count,dict(stages))
            assert sum(count)==[[490,110],[465,67]][alt][k]
            panels.append((label,tags,dev))
    print('history changes',changes)
    return panels,groups,names


if __name__=='__main__':
    build(Path(sys.argv[1]))
