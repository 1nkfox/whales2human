"""Second search, made after the first proved blind. A window is a candidate if at least 2 coda-like groups hold most of its clicks, or
at least 2 groups fit a real coda rhythm (same number of clicks, every gap within 15% after scaling to equal length)."""
import sys,numpy as np,pandas as pd
d=pd.read_parquet(sys.argv[1]); g=np.random.default_rng(0); c=pd.read_csv(sys.argv[2]); I=c[[x for x in c.columns if x.startswith('ICI')]].to_numpy(float); C=[r[r>0] for r in I]; C=[x for x in C if 3<=len(x)<=19]
B={}; [B.setdefault(len(x),[]).append(x/x.sum()) for x in C]; B={k:np.array(v) for k,v in B.items()}
half=g.permutation(len(C)); PL=[C[i] for i in half[:len(C)//2]]; LB={}; [LB.setdefault(len(C[i]),[]).append(C[i]/C[i].sum()) for i in half[len(C)//2:]]; LB={k:np.array(v) for k,v in LB.items()}
def groups(t): return [x for x in np.split(t,np.flatnonzero(np.diff(t)>.6)+1) if 4<=len(x)<=20 and x[0]>.6 and x[-1]<59.4 and .03<=np.median(np.diff(x))<=.4]
def fit(x):
    q=np.diff(x); b=LB.get(len(q)); return b is not None and .15<q.sum()<3 and bool((np.abs(b*q.sum()/q-1).max(1)<.15).any())
def score(t):
    G=groups(t); return len(G),sum(map(len,G))/max(len(t),1),sum(fit(x) for x in G)
def cand(s): return (s[0]>=2 and s[1]>=.6,s[2]>=2)
def plant(t,k):
    for _ in range(300):
        s=np.sort(g.uniform(1,55,k))
        if np.diff(s).min()>3: break
    return np.sort(np.r_[t,np.concatenate([a+np.r_[0,np.cumsum(PL[g.integers(len(PL))])] for a in s])])
T=lambda q:[np.asarray(t,float) for t in q.click_times_s]
for name,q in (('0-3 clicks',d[d.clicks<4]),('4-49 clicks',d[d.clicks.between(4,49)]),('50-399 clicks',d[d.clicks.between(50,399)])):
    p=q.sample(min(300,len(q)),random_state=1)
    for k in(3,6): A=np.array([cand(score(plant(t,k))) for t in T(p)]); print(f'{name}: {k} codas planted, found by share {A[:,0].mean():.0%}, by rhythm {A[:,1].mean():.0%}, either {A.any(1).mean():.0%}')
    if len(q)<5000:
        S=[score(t) for t in T(q)]; A=np.array([cand(s) for s in S]); sh=np.array([cand(score(np.r_[t[0],t[0]+np.cumsum(g.permutation(np.diff(t)))])) for t in T(q)]); print(f'{name}: real {len(q)} windows, by share {A[:,0].sum()}, by rhythm {A[:,1].sum()}, either {A.any(1).sum()} | shuffled {sh[:,0].sum()}, {sh[:,1].sum()}, {sh.any(1).sum()}')
