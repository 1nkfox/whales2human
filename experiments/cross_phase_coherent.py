"""Independent audit of shared phase, delay and assignment on the fixed May roster."""
from argparse import ArgumentParser
from pathlib import Path
from hashlib import sha256
from struct import unpack_from as read, pack
from collections import Counter, defaultdict
from statistics import median
from itertools import product, permutations, combinations
import numpy as np
import subprocess


if not __debug__:
    raise RuntimeError('Assertions required')
PIN = 'bf967176bb164c1a0a5417f8783483c2d13f7b7dca2a13dedde3c06201a6baac'
BINS = np.arange(9,69)
DELAYS = 2048
EPS = 1e-12


def pinned(p,h):
    assert not p.is_symlink() and p.is_file() and p.stat().st_size<10_000_000
    raw=p.read_bytes()
    assert sha256(raw).hexdigest()==h
    return raw


def book(raw):
    # Read numbers in the pinned, single-sheet BIFF workbooks. Do not evaluate formulas.
    assert raw[:8]==bytes.fromhex("d0cf11e0a1b11ae1")
    sec=[raw[n:n+512] for n in range(512,len(raw),512)]
    assert read('<I',raw,44)==(1,)
    fat=read('<128I',sec[read('<I',raw,76)[0]])
    def chain(k):
        used=set()
        buf=bytearray()
        while k<0xfffffffa:
            assert k not in used
            used.add(k)
            buf.extend(sec[k])
            k=fat[k]
        assert k==0xfffffffe
        return buf
    root=chain(read('<I',raw,48)[0])
    offset=root.find("Workbook\0".encode("utf-16le"))
    assert offset>=0 and not offset%128
    start,size=read('<IQ',root,offset+116)
    assert 4096<=size<len(raw)
    stream=chain(start)[:size]
    def walk(k):
        while k<size:
            op,n=read('<HH',stream,k)
            if op==10: return
            assert k+n+4<=size and op not in (6,0x206,0x406,0x4bc,0x221,0x2f)
            yield op,stream[k+4:k+n+4]
            k+=n+4
    [sheet]=[read('<I',b)[0] for op,b in walk(0) if op==0x85]
    result=defaultdict(dict)
    for op,b in walk(sheet):
        if op in (0x203,0x27e,0xbd):
            i,j=read('<HH',b)
            if op==0x203:
                nums=[read('<d',b,6)[0]]
            else:
                nums=[]
                for k in range(6,len(b)-3,6):
                    v=read('<i',b,k)[0]
                    n=(v>>2) if v&2 else read('<d',pack('<ii',0,v&~3))[0]
                    nums.append(n/100 if v&1 else n)
            for x,v in enumerate(nums,j):
                assert x not in result[i+1] and np.isfinite(v)
                result[i+1][x]=v
    return result


def decode(source,decoder):
    assert source[:4]==b'fLaC'
    fields=int.from_bytes(source[18:26],'big')
    assert fields>>36==60000*256+15
    output=subprocess.run([decoder,'-d','-s','-c','--force-raw-format','--endian=little',
                           '--sign=signed','-'],input=source,stdout=subprocess.PIPE,
                          timeout=60,check=True)
    y=np.frombuffer(output.stdout,dtype="<i2")
    assert len(y)==fields%(1<<36)
    return y


def inputs(root,decoder):
    text=pinned(Path(__file__).with_name('sensor-shape.sha256'),PIN).decode()
    pins={f:h for h,f in map(str.split,text.splitlines())}
    marks={}
    for name in sorted(pins):
        if not name.endswith('.xls'):
            continue
        for line,row in book(pinned(root/name,pins[name])).items():
            ticks=np.array([round(60000*row[j]) for j in sorted(row) if j>=4])
            assert len(ticks)==row[0] and row[1] in (0,1) and min(np.diff(ticks))>0
            marks[name[:-4],line]=ticks
    pool=[k for k in marks if len(marks[k])>=4]
    assert len(marks)==177 and len(pool)==176
    a,b=[[k for k in pool if k[0][5]==s] for s in 'ab']
    edges=[(i,j) for i,j in product(a,b) if len(marks[i])==len(marks[j])
           and max(abs(np.diff(marks[i]-marks[j])))<=120]
    degree=Counter(v for pair in edges for v in pair)
    groups=defaultdict(list)
    for i,j in edges:
        if degree[i]==degree[j]==1:
            groups[i[0],j[0]].append((i,j))
    assert sorted(map(len,groups.values()))==[9,13]
    for labels,pairs in sorted(groups.items()):
        pairs.sort(key=lambda ij:marks[ij[0]][0])
        times=[marks[j][0]-marks[i][0] for i,j in pairs]
        assert all(abs(t-median(times[:k]+times[k+1:]))<=900 for k,t in enumerate(times))
        opening=[]
        later=[]
        for side,key in enumerate(labels):
            audio=decode(pinned(root/(key+'.flac'),pins[key+'.flac']),decoder)
            peaks=np.array([marks[p[side]][:4] for p in pairs])
            all_marks=np.concatenate([m for (k,_),m in marks.items() if k==key])
            assert all(np.count_nonzero(abs(all_marks-t)<=1560)==1 for t in peaks[:,3])
            assert np.min(peaks)>=0 and peaks[:,3].min()>1440 and peaks[:,3].max()+1441<=len(audio)
            opening.append(audio[peaks[:,:3,None]+np.arange(240)])
            later.append(audio[peaks[:,3,None]+np.arange(-1441,1441)])
        use=[not (i[0].endswith('_16') and i[1] in (20,21,24)) for i,j in pairs]
        yield labels,np.array(opening,float),np.array(later,float),np.array(use)


def unit(x,mode,amplitude=False):
    a=x.copy()
    if 'center' in mode:
        a-=a.mean(axis=-1,keepdims=True)
    if 'hann' in mode:
        a*=np.hanning(240)
    z=np.fft.rfft(a,256)[...,BINS]
    den=np.sqrt((abs(z)**2).mean(axis=-1,keepdims=True)) if amplitude else abs(z)
    return np.divide(z,den,where=den>0,out=np.zeros_like(z))


def sweep(q):
    # The bin offset supplies a phase ramp. Include it for complex comparisons.
    a=np.zeros(q.shape[:-1]+(DELAYS,),complex)
    a[...,BINS]=q
    return np.fft.ifft(a,axis=-1)*(DELAYS/len(BINS))


def closed(surface):
    # For each possible delay d12, optimize d23 with d13=d12+d23.
    x,y,z=surface
    peak_bound=y.max()+z.max()
    best=-1
    for i in np.argsort(-x):
        if x[i]+peak_bound<=best:
            break
        best=max(best,x[i]+(np.roll(y,-i)+z).max())
    return best/3


def check_opening(segments,mode):
    a,b=unit(segments,mode)
    perms=np.array(list(permutations(range(3))))
    loose=[]
    constrained=[]
    residual=[]
    for x,y in zip(a,b):
        q=x[None]*y[perms].conj()
        curves=abs(sweep(q[:,[0,0,1]]*q[:,[1,2,2]].conj()))
        values=curves.max(axis=-1).mean(axis=-1)
        limited=np.array([closed(grid) for grid in curves])
        assert (limited<=values+EPS).all()
        for v in (values,limited):
            assert np.sort(v)[-1]-np.sort(v)[-2]>EPS
        loose.append(values.argmax())
        constrained.append(limited.argmax())
        i,j,k=curves[0].argmax(axis=1)
        residual.append(abs((i+k-j+1024)%DELAYS-1024)/8)
    print(mode,'opening free, closed, changed, identity closure >1 sample',
          loose.count(0),constrained.count(0),sum(i!=j for i,j in zip(loose,constrained)),
          sum(v>1 for v in residual))


def hungarian(matrix):
    # One augmenting path per row. Solve the minimum-cost problem on negated scores.
    n=len(matrix)
    cost=(-matrix).tolist()
    u,v,owner,prev=([0]*(n+1) for _ in range(4))
    for row in range(1,n+1):
        seen=[False]*(n+1)
        dist=[float('inf')]*(n+1)
        owner[0]=row
        j=0
        while owner[j]:
            seen[j]=True
            i=owner[j]
            best=float('inf')
            for k in range(1,n+1):
                if not seen[k]:
                    reduced=cost[i-1][k-1]-u[i]-v[k]
                    if reduced<dist[k]:
                        dist[k],prev[k]=reduced,j
                    if dist[k]<best:
                        best,chosen=dist[k],k
            for k in range(n+1):
                if seen[k]:
                    u[owner[k]]+=best
                    v[k]-=best
                else:
                    dist[k]-=best
            j=chosen
        while j:
            owner[j]=owner[prev[j]]
            j=prev[j]
    idx=np.array(owner[1:])-1
    score=matrix[idx,np.arange(n)].sum()
    assert len(set(idx))==n and abs(score-v[0])<1e-9
    return score,idx


def score(m):
    n=len(m)
    diag=np.diag(m)
    delta=diag[:,None]+diag[None,:]-m-m.T
    i,j=np.triu_indices(n,1)
    win=np.count_nonzero(delta[i,j]>EPS)
    tie=np.count_nonzero(abs(delta[i,j])<=EPS)
    best,idx=hungarian(m)
    # Certify uniqueness by forbidding each assigned edge in turn.
    for j,k in enumerate(idx):
        alt=m.copy()
        alt[k,j]=-100.
        assert best-hungarian(alt)[0]>EPS
    return (float(win+.5*tie),int(sum(idx==np.arange(n))))


def cycles(m):
    eligible=improved=0
    for a,b,c in combinations(range(len(m)),3):
        triple=m[np.ix_([a,b,c],[a,b,c])]
        baseline=triple.trace()
        if all(triple[i,i]+triple[j,j]-triple[i,j]-triple[j,i]>EPS
               for i,j in combinations(range(3),2)):
            eligible+=1
            improved+=int(max(triple[np.arange(3),idx].sum()
                              for idx in ([1,2,0],[2,0,1]))>baseline+EPS)
    return int(improved),eligible


def matrices(a,b):
    q=a[:,None]*b[None].conj()
    z=sweep(q)
    free=abs(z).max(axis=-1).mean(axis=2)
    shared=abs(z).mean(axis=2).max(axis=-1)
    curve=abs(z.mean(axis=2))
    peak=curve.max(axis=-1)
    assert (peak<=shared+EPS).all() and (shared<=free+EPS).all()
    return free,shared,curve


def coherent(a,b):
    return abs(sweep((a[:,None]*b[None].conj()).mean(axis=2))).max(axis=-1)


def challenge(a,b):
    # Arbitrary per-bin phase response and, separately, fit odd and score even.
    q=a[:,None]*b[None].conj()
    unrestricted=abs(q.mean(axis=2)).mean(axis=-1)
    train=sweep(q[:,:,::2].mean(axis=2))
    test=sweep(q[:,:,1::2].mean(axis=2))
    index=np.argmax(abs(train),axis=-1)[...,None]
    fit=np.take_along_axis(train,index,axis=-1)
    held=np.take_along_axis(test,index,axis=-1)
    signed=(held*fit.conj()/abs(fit)).real[...,0]
    return score(unrestricted),score(signed)


def excerpts(w,shift=0):
    return w[:,1+shift:2881+shift].reshape(len(w),12,240)


def fourth(raw,use,mode):
    clips=np.stack([excerpts(w) for w in raw])
    a,b=unit(clips,mode)
    for label,sl in [('before',slice(0,5)),('after',slice(7,12))]:
        free,shared,curve=matrices(a[:,sl],b[:,sl])
        choice=curve.max(axis=-1)
        print(mode,label,'independent, common delay, coherent, cycles',
              score(free),score(shared),score(choice),cycles(free))
    left,right=a[:,7:],b[:,7:]
    rev=unit(clips[1,:,7:,::-1],mode)
    print('rotations',[score(coherent(left,np.roll(right,h,axis=1))) for h in range(1,5)],
          'reversed',score(coherent(left,rev)))
    loud=unit(clips[:,:,7:],mode,amplitude=True)
    print('with amplitude',score(coherent(*loud)))
    clean=np.all((clips>-32768)&(clips<32767),axis=(0,2,3))
    print('no clipping, omit disputed, both',[(int(k.sum()),score(choice[np.ix_(k,k)]))
          for k in (clean,use,clean&use)])
    lag=(np.arange(DELAYS)+1024)%DELAYS-1024
    print('bounded delay',[(k,score(curve[:,:,np.abs(lag)<=k*8].max(axis=2)))
                           for k in (30,6,0)])
    print('drop window',[score(coherent(np.delete(left,i,axis=1),np.delete(right,i,axis=1)))
                         for i in range(5)])
    shifts=[[unit(excerpts(w,k)[:,7:],mode) for k in (-1,0,1)] for w in raw]
    print('shift by file',[score(coherent(x,y)) for x,y in product(*shifts)])
    if mode=='hann':
        print('identity offsets in samples',list(map(float,lag[curve[np.arange(len(a)),
              np.arange(len(a))].argmax(axis=1)]/8)))
        print('fixed phase per bin, then fit odd and score even')
        print('before',challenge(a[:,:5],b[:,:5]),'after',challenge(left,right))
        print('rotations',[challenge(left,np.roll(right,k,axis=1)) for k in range(1,5)])
        print('reverse',challenge(left,rev))


def checks():
    # A cycle beats the correct assignment despite three true pairwise wins.
    example=.5*np.eye(3)+.9*np.roll(np.eye(3),1,axis=1)
    assert score(example)==(3.,0) and cycles(example)==(1,1)
    rng=np.random.default_rng(42)
    for n in range(2,7):
        a=rng.standard_normal((n,n))
        best=max(a[np.arange(n),list(p)].sum() for p in permutations(range(n)))
        assert abs(hungarian(a)[0]-best)<EPS
    # Compare circular search with explicit phase ramps.
    q=np.exp(1j*rng.uniform(-np.pi,np.pi,(3,60)))
    samples=np.arange(0,2048,13)
    direct=q@np.exp(2j*np.pi*np.outer(BINS,samples)/DELAYS)/60
    assert np.max(abs(sweep(q)[:,samples]-direct))<EPS
    s=rng.random((3,2048))
    x,y,z=s
    exhaustive=max(x[k]+max(np.roll(y,-k)+z) for k in range(2048))/3
    assert abs(closed(s)-exhaustive)<EPS


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('data',type=Path)
    parser.add_argument('--decoder',required=True,type=Path,help='Trusted local FLAC decoder')
    args=parser.parse_args()
    decoder=args.decoder.resolve(strict=True)
    assert decoder.name=='flac' and decoder.is_file()
    checks()
    print('Scores give swaps won with half ties, then exact individual links.')
    print('Cycles give profitable wrong cycles, then triples winning every swap.')
    for group,opening,recordings,screen in inputs(args.data,decoder):
        print('File pair',group)
        for option in ('raw','center','hann','center hann'):
            check_opening(opening,option)
            fourth(recordings,screen,option)
