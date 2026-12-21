"""Independent check by integer PCM seeks and augmented least squares."""
from collections import defaultdict
from hashlib import sha256
from math import fsum, log, sqrt
from pathlib import Path
import sys

import numpy as np
import soundfile as sf
import xlrd


def crest(root,manifest):
    pins={'inputs.sha256':'1adef0b722b52b61235717c3a09cc25107e02c18f135b1fc55a821721643c78b',
          'may-audio.sha256':'79b905ad4ea01a7eb9f2bc1d3777592b3ef12242848f2f08089458058c8f8a86'}
    paths = {}
    for name,digest in pins.items():
        text = (manifest/name).read_bytes()
        assert sha256(text).hexdigest()==digest
        for line in text.decode().splitlines():
            if any(s in line for s in ('sw140a_Coda','sw143a_Coda')):
                h,filename = line.split()
                file = root/Path(filename).name
                assert sha256(file.read_bytes()).hexdigest()==h
                paths[file.name] = file
    data = defaultdict(list)
    assert len(paths)==26
    for name,xls in paths.items():
        if xls.suffix!='.xls':
            continue
        sheet = xlrd.open_workbook(str(xls)).sheet_by_index(0)
        with sf.SoundFile(paths[xls.stem+'.flac']) as wave:
            assert wave.samplerate==60000 and wave.channels==1
            for i in range(1,sheet.nrows):
                row = sheet.row_values(i)
                t = [int(round(60000*x)) for x in row[4:] if x!='']
                if row[1] not in {0,1} or len(t)!=row[0] or len(t)<3:
                    continue
                if t[0]<1200 or t[2]>len(wave)-1200 or any(y<x+1200 for x,y in zip(t,t[1:])):
                    continue
                def window(pos):
                    wave.seek(pos)
                    return [int(z)/2**31 for z in wave.read(240,dtype='int32')]
                a,b,c = map(window,t[:3])
                x,y,z = [max(map(abs,w)) for w in (a,b,c)]
                ratio = y/sqrt(fsum(v*v for v in b)/len(b))
                def noise(j):
                    wave.seek(j-960)
                    arr = wave.read(600,dtype='int32')
                    return sqrt(fsum((int(n)/2**31)**2 for n in arr)/600)
                row = [x,y,log(ratio),int(y>=.999),sqrt(fsum(v*v for v in b)/len(b)),
                       noise(t[0]),noise(t[1]),int(z>=.999)]
                data[name].append((t[2]+240,i+1,t[0]-960,row))
    all_rows,subset = [],[]
    pairs = 0
    for file,items in data.items():
        pairs += sum(max(t[2],u[2])<min(t[0],u[0]) for i,t in enumerate(items) for u in items[:i])
        for end,i,start,v in sorted(items):
            all_rows.append((file,v))
        remaining = list(items)
        while remaining:
            end,_,_,v = min(remaining)
            subset.append((file,v))
            remaining = [q for q in remaining if q[2]>=end]
    print('count, intersecting pairs, disjoint rows',len(all_rows),pairs,len(subset))
    return all_rows,subset


def solve(records,day):
    test = np.array([name.startswith('sw'+day) for name,v in records])
    x = np.asarray([v for name,v in records])
    train = x[~test,:]
    out = []
    for cols in ([0,1],[0,1,2],[0,1,3],[0,1,4],[0,1,3,4,5,6],[0,1,3,4,5,6,2]):
        mu = train[:,cols].mean(axis=0)
        sigma = np.std(train[:,cols],axis=0)
        sigma[sigma==0] = 1
        A = np.column_stack((np.ones(len(x)),(x[:,cols]-mu)/sigma))
        penalty = np.diag([0]+[sqrt(10)]*len(cols))
        beta = np.linalg.lstsq(np.vstack((A[~test],penalty)),np.r_[train[:,-1],np.zeros(len(penalty))],rcond=None)[0]
        pred = np.clip(A[test]@beta,0,1)
        out.append(np.mean((x[test,-1]-pred)**2))
    out.append(np.mean((x[test,-1]-x[test,3])**2))
    return np.asarray(out)


def check(path,manifest):
    rows,disjoint = crest(path,manifest)
    for records in [rows,[r for r in rows if not r[1][3]],disjoint]:
        for day in ['140','143']:
            losses = solve(records,day)
            print('test',day,len(records),'losses',*losses)
            if records is rows:
                ref = {'140':[.107520633,.100479377,.080549359,.088539408,.074064530,.074909896,.102272727],
                       '143':[.181648948,.170793769,.147280221,.170283454,.141414583,.140380107,.201183432]}
                np.testing.assert_allclose(losses,ref[day],atol=1e-8,rtol=0)
    for day in ('140','143'):
        all_deltas = []
        for file in sorted(set(x for x,v in rows)):
            losses = solve([r for r in rows if r[0]!=file],day)
            all_deltas.append([losses[0]-losses[1],losses[4]-losses[5]])
        print('omission min, max, positive by test day',day,np.min(all_deltas,axis=0),
              np.max(all_deltas,axis=0),np.sum(np.asarray(all_deltas)>0,axis=0))


if __name__=='__main__':
    check(Path(sys.argv[1]),Path(__file__).parent)
