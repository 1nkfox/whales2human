"""Opening sound vs recency. No training."""
import csv
from collections import Counter, defaultdict
from decimal import Decimal as D
import hashlib
from pathlib import Path
import subprocess
import sys
import numpy as np
from scipy.io import wavfile
from scipy.stats import binom
import xlrd

exp = Path(__file__).resolve().parents[1]
days = {'CETI22-027':'2022-07-09'}
for i,j in zip([70,86,104,109,116,157,184,192,205,221,225,232],[1,2,3,4,4,7,10,10,13,13,13,15]):
    days[f'CETI23-{i:03d}'] = f'2023-03-{j:02d}'


def audio(path):
    if path.suffix == '.WAV':
        rate,x = wavfile.read(path,mmap=True)
        assert rate==96000
        return rate,x if x.ndim==1 else x[:,0]
    raw = subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(path),
                                   '-af','pan=mono|c0=c0','-f','f64le','-'])
    return 60000,np.frombuffer(raw,'<f8')


def feature(x,fs,t,offset=0):
    ms = fs//1000
    k = int(t*fs+D('.5'))+(offset-1)*ms
    if k<0 or k+4*ms>len(x):
        return
    v = x[k:k+4*ms].astype(float)
    z = np.fft.rfft((v-v.mean())*np.hanning(len(v)))
    a = np.linalg.norm(z[12:96].reshape(21,4),axis=1)
    if a.any():
        return a/np.linalg.norm(a), np.log(max(1e-15,np.sqrt(np.mean(v*v))))


def symbol(t,ok):
    g = [b-a for a,b in zip(t,t[1:])]
    if ok and 2<=len(g)<=40 and min(g)>0:
        r = round(g[-1]*(len(g)-1)/sum(g[:-1]),9)
        return int(r>=D('.8'))+int(r>D('1.25'))


def rows(path,may):
    sh = xlrd.open_workbook(str(path)).sheet_by_index(0)
    for i in range(int(may),sh.nrows):
        v = sh.row_values(i)
        t = [D(str(x)) for x in v[4 if may else 0:] if x!='']
        if may:
            t.sort()
        if len(t)>=2-int(may):
            yield t[0],i+1,t,symbol(t,not may or len(t)==v[0]),v[1] if may else None


def similar(a,c,d):
    if all(x is not None for x in [a,c,d]):
        return bool((a[0]-c[0])@d[0]>1e-12)


def duplicate(t,u):
    return len(t)==len(u) and all(abs((b-a)-(d-c))<=D('.002')
                                   for a,b,c,d in zip(t,t[1:],u,u[1:]))


def prepare(root,detectors):
    pins = {}
    for f in ['paired-opening.sha256','missed-codas/inputs.sha256']:
        for line in (exp/f).read_text().splitlines():
            h,p = line.split()
            pins[p] = h
    files = sorted(r['path'] for r in csv.DictReader(
        (exp/'remote-shortage-files.tsv').read_text().splitlines(),delimiter='\t'))
    for p in files:
        if hashlib.sha256((root/p).read_bytes()).hexdigest()!=pins[p]:
            raise ValueError(p)
    alt = defaultdict(list)
    for mode,path in zip('AB',detectors):
        with open(path) as f:
            for i,r in enumerate(csv.DictReader(f),2):
                t = list(map(D,r['times'].split()))
                alt[r['rec'],mode].append((t[0],i,t,symbol(t,True),None))
    panels = defaultdict(list)
    flow = defaultdict(Counter)
    for p in files:
        if not p.endswith('.xls'):
            continue
        path = root/p
        stem = path.stem
        if stem in ('sw140b_Coda_27','sw143a_Coda_8'):
            continue
        may = stem.startswith('sw')
        day = ('2018-05-20' if stem.startswith('sw140') else '2018-05-23') if may else days.get(stem,'?')
        fs,x = audio(path.with_suffix('.flac' if may else '.WAV'))
        for mode in ['xls']+([] if may else list('AB'[:len(detectors)])):
            name = mode+'-'+('May' if may else 'Remote' if day!='?' else 'unknown')
            cnt = flow[name]
            s = sorted(rows(path,may) if mode=='xls' else alt[stem,mode])
            cnt.update(files=1,rows=len(s))
            for i in range(3,len(s)):
                w = s[i-3:i+1]
                t = [r[2] for r in w]
                a,b,c,d = [r[3] for r in w]
                if not all(0<q[0]-p[0]<=10 for p,q in zip(t,t[1:])):
                    cnt['clock']+=1
                elif None in [a,b,c] or max(z[-1] for z in t[:3])>t[3][0]-D('.1'):
                    cnt['history']+=1
                elif a==c:
                    cnt['same']+=1
                else:
                    cnt['eligible']+=1
                    on = [t[j][0] for j in (0,2,3)]
                    f = [feature(x,fs,u) for u in on]
                    pick = similar(*f)
                    if pick is None:
                        cnt['abstain']+=1
                        continue
                    cnt['switch']+=pick
                    if d is None or t[3][1]*fs<=int(on[-1]*fs+D('.5'))+fs*3//1000:
                        cnt['missing']+=1
                        continue
                    l,h,k = [v[1] for v in f]
                    panels[name].append(dict(file=stem,day=day,i=i,line=w[-1][1],a=a,b=b,c=c,d=d,
                        pick=pick,level=abs(l-k)<abs(h-k),before=similar(*(feature(x,fs,u,-20) for u in on)),
                        diff=f[0][0]-f[1][0],sound=f[2][0],roles=[r[4] for r in w],
                        clear=all(p[-1]<q[0] for p,q in zip(t,t[1:])),
                        unique=not any(duplicate(p,q) for p,q in zip(t,t[1:]))))
    return panels,flow


def power(n):
    return binom.sf(binom.ppf(.95,n,.5),n,.65)


def support(panel):
    last = defaultdict(lambda:-4)
    counts = Counter()
    for r in panel:
        if r['pick'] and r['i']-last[r['file']]>=4:
            last[r['file']]=r['i']
            counts[r['day']]+=1
    print(len(panel),sum(r['pick'] for r in panel),sum(counts.values()),
          round(power(sum(counts.values())),4),dict(counts))


if __name__=='__main__':
    panels,flow = prepare(Path(sys.argv[1]),sys.argv[3:])
    print('first n',next(n for n in range(1,500) if power(n)>=.8))
    for name,panel in sorted(panels.items()):
        print(name,dict(flow[name]))
        support(panel)
