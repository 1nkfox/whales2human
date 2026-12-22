"""Paired coda waveform phase, with no mark times in the assignment score."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, permutations
from pathlib import Path
import runpy
from statistics import median
import subprocess

import numpy as np


HERE = Path(__file__).parent
FS = 60000
PIN = 'bf967176bb164c1a0a5417f8783483c2d13f7b7dca2a13dedde3c06201a6baac'
READER = '6d3024d4c1286accfd717e5d11deb7fa92abad295d91fa4a39c1dba7f4b06c26'
ORDERS = list(permutations(range(3)))
PAIR = list(combinations(range(3),2))


def verify(path,key,size=3000000):
    if not __debug__ or path.is_symlink() or not path.is_file() or path.stat().st_size>size:
        raise ValueError('Check flags or input')
    raw = path.read_bytes()
    if sha256(raw).hexdigest()!=key:
        raise ValueError('Check version of '+path.name)
    return raw


def roster(opt):
    reader = HERE/'burst_input.py'
    verify(reader,READER)
    lib = runpy.run_path(str(reader))
    text = verify(HERE/'sensor-shape.sha256',PIN).decode()
    pins = {f:key for key,f in map(str.split,text.splitlines())}
    rows = []
    for name in sorted(pins):
        if not name.endswith('.xls'):
            continue
        raw = verify(opt.data/name,pins[name])
        sheet = lib['cells'](lib['workbook'](raw))
        for line,row in sorted(sheet.items()):
            ts = tuple(round(row[k]*FS) for k in sorted(row) if k>=4)
            if row.get(1) not in (0,1) or len(ts)!=row[0] or not ts or ts[0]<0 or any(
                    y<=x for x,y in zip(ts,ts[1:])):
                continue
            rows.append((name[:-4],line+1,ts))
    print('valid and >=4',len(rows),sum(len(x[2])>=4 for x in rows))
    a,b = [[v for v in rows if v[0][5]==tag and len(v[2])>=4] for tag in 'ab']
    links = [(x,y) for x in a for y in b if len(x[2])==len(y[2])
             and max(abs(np.diff(x[2])-np.diff(y[2])))<=120]
    freq = Counter(v for pair in links for v in pair)
    by = defaultdict(list)
    for x,y in links:
        if freq[x]==freq[y]==1:
            by[x[0],y[0]].append((x,y))
    selected = {}
    for pair,group in sorted(by.items()):
        if len(group)<4:
            continue
        offsets = [y[2][0]-x[2][0] for x,y in group]
        keep = [v for j,v in enumerate(group)
                if abs(offsets[j]-median(offsets[:j]+offsets[j+1:]))<=900]
        selected[pair] = sorted(keep,key=lambda v:v[0][2][0])
        print('roster',pair,len(group),len(keep))
    assert len(rows)==177 and sum(len(x[2])>=4 for x in rows)==176
    assert [len(g) for g in selected.values()]==[9,13]
    return selected,rows,pins


def decode(root,decoder,name,pins):
    raw = verify(root/(name+'.flac'),pins[name+'.flac'],40000000)
    assert raw[:4]==b'fLaC' and raw[4]&127==0 and raw[5:8]==b'\x00\x00\x22'
    bits = int.from_bytes(raw[18:26],'big')
    n = bits%2**36
    assert bits>>36==(FS<<8)|15 and 0<n<=45000000
    pcm = subprocess.run([decoder,'-d','-s','-c','--force-raw-format','--endian=little',
                          '--sign=signed','-'],input=raw,stdout=subprocess.PIPE,
                         timeout=90,check=True).stdout
    assert len(pcm)==2*n
    return np.frombuffer(pcm,dtype='<i2')


def main():
    parser = ArgumentParser()
    parser.add_argument('data',type=Path)
    parser.add_argument('--decoder',type=Path,required=True)
    opt = parser.parse_args()
    selected,rows,pins = roster(opt)
    for files,group in selected.items():
        audio = {name:decode(opt.data,opt.decoder,name,pins) for name in files}
        for xy in group:
            assert all(x[2][0]>=30 and x[2][2]+1680<=len(audio[x[0]]) for x in xy)
        print('complete windows',len(group))


if __name__=='__main__':
    main()
