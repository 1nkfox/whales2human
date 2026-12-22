"""Upper bound for binary cue corrections on fixed, held-pair predictions.
Hindsight oracle only; never use the relabeled cues for a real forecast.
"""
import argparse
import csv
import hashlib
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import numpy as np
from buzz_issue_gates import collect
from buzz_time_direction import fit, weights_mse, PAIRS
from buzz_rdx import read_table

PINS={"buzz_issue_gates.py":"2f6a397e54ae050fc92becfeb8991797025fdbc784dcfbb3b4443b8052aaa1ba",
      "buzz_time_direction.py":"68d9d9d26dce7dafd4e06351b5fa9f8e4968f40bacfd968fd6e3f21719769fa1",
      "buzz_rdx.py":"eeef8d547b107c13b0052360e4b9e401fdaa4722a81a290ef91368ad9184664b"}

def parent(data):
    for name,pin in PINS.items():
        assert hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()==pin
    allrows,_=collect(read_table(data))
    rows=[e for e in allrows if e["y"] is not None]
    assert len(rows)==1766 and len(allrows)==1767
    assert len({e["Brow"] for e in rows})==len(rows)
    for pair in PAIRS:
        tr=[e for e in rows if e["pair"]!=pair]
        te=[e for e in rows if e["pair"]==pair]
        for model in ("own","joint","past"):
            predict,beta=fit(tr,model)
            for e in te:e[model+"_p"]=predict(e)
    print("parent",*[f"{m}={np.sqrt(weights_mse(rows,m+'_p')):.9f}" for m in ("own","joint","past")])
    groups=defaultdict(list)
    for e in rows:groups[e["pair"],e["recipient"]].append(e)
    return dict(sorted(groups.items()))

def curve(residual, flag, positive=True):
    """For each exact number of flips choose extremes, then prefix-max."""
    n=len(flag);r=residual-np.mean(residual)
    zeros=np.flatnonzero(flag==0);ones=np.flatnonzero(flag==1)
    n0,n1=len(zeros),len(ones)
    z= zeros[np.argsort(r[zeros],kind="stable")]
    o= ones[np.argsort(r[ones],kind="stable")]
    best=np.full(n+1,-np.inf);choice=[None]*(n+1)
    original_sum=np.sum(r[ones])
    for sign in ((1,) if positive else (1,-1)):
        add=z[::-1] if sign==1 else z
        remove=o if sign==1 else o[::-1]
        a=np.r_[0,np.cumsum(r[add])];b=np.r_[0,np.cumsum(r[remove])]
        for k in range(n+1):
            u=np.arange(max(0,k-n1),min(k,n0)+1)
            v=k-u;m=n1+u-v
            s=original_sum+a[u]-b[v]
            g=np.zeros(len(u))
            valid=(m>0)&(m<n)&(sign*s>0)
            g[valid]=s[valid]**2/(m[valid]*(n-m[valid]))
            i=int(np.argmax(g))
            if g[i]>best[k]:
                best[k]=g[i];choice[k]=(int(u[i]),int(v[i]),sign)
    for k in range(1,n+1):
        if best[k-1]>=best[k]:
            best[k]=best[k-1];choice[k]=choice[k-1]
    return best,choice

def witness(residual,flag,choice,positive=True):
    r=residual-np.mean(residual)
    u,v,sign=choice
    z=np.flatnonzero(flag==0);o=np.flatnonzero(flag==1)
    z=z[np.argsort(r[z],kind="stable")];o=o[np.argsort(r[o],kind="stable")]
    add=(z[::-1] if sign==1 else z)[:u]
    remove=(o if sign==1 else o[::-1])[:v]
    f=flag.copy();f[add]=1;f[remove]=0
    p=np.full(len(f),np.mean(residual))
    if np.any(f==0) and np.any(f==1):
        a,b=[np.mean(residual[f==j]) for j in (0,1)]
        if (not positive) or b>=a:p=np.where(f==1,b,a)
    return f,p

def get_curves(groups):
    info={}
    for key,rows in groups.items():
        r=np.array([e["y"]-e["joint_p"] for e in rows])
        f=np.array([e["past"] for e in rows],dtype=int)
        assert np.all(np.isin(f,[0,1]))
        pos,pc=curve(r,f,True);anysign,ac=curve(r,f,False)
        for k in range(len(f)+1):
            for positive,g,c in ((True,pos,pc),(False,anysign,ac)):
                flag,p=witness(r,f,c[k],positive)
                assert np.sum(flag!=f)<=k
                assert abs(np.var(r)-np.mean((r-p)**2)-g[k])<1e-8
        info[key]=dict(n=len(r),r=r,f=f,bias=float(np.var(r)),raw=float(np.mean(r*r)),
                       rows=rows,pos=pos,pc=pc,anysign=anysign,ac=ac)
    return info

def combine(info, q, field="pos", omit=None):
    rows=defaultdict(list);counts=0
    for (pair,rec),g in info.items():
        if pair==omit:continue
        k=(q.numerator*g["n"])//q.denominator
        choice=g["pc" if field=="pos" else "ac"][k]
        counts+=choice[0]+choice[1]
        rows[pair].append((g["bias"],max(0,g["bias"]-g[field][k])))
    pairs={p:np.mean(v,axis=0) for p,v in rows.items()}
    a,b=np.mean(list(pairs.values()),axis=0)
    return float(np.sqrt(a)),float(np.sqrt(b)),float(1-np.sqrt(b/a)),counts,pairs

def first_cap(info,field="pos"):
    points=sorted({Fraction(k,g["n"]) for g in info.values() for k in range(g["n"]+1)})
    for q in points:
        if combine(info,q,field)[2]>=.05:return q
    return None

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data",type=Path);parser.add_argument("--details",type=Path,required=True)
    arg=parser.parse_args()
    groups=parent(arg.data);info=get_curves(groups)
    largest=max(PAIRS,key=lambda p:sum(g["n"] for (pair,_),g in info.items() if pair==p))
    for (pair,rec),g in info.items():
        print("direction",pair,rec,g["n"],"positive",g["f"].sum(),"bias",g["bias"],"observed raw",g["raw"],
              "zero flip positive gain mse",g["pos"][0],"zero flip anysign gain mse",g["anysign"][0])
    fixed=[Fraction(x,100) for x in (0,1,2,5,10,12,20)]
    caps={f:first_cap(info,f) for f in ("pos","anysign")}
    for q in fixed+sorted({q for q in caps.values() if q is not None and q not in fixed}):
        for f in ("pos","anysign"):
            bias,rmse,gain,count,pairs=combine(info,q,f)
            print("budget",str(q),f,"bias",bias,"oracle",rmse,"gain",gain,"flips",count,
                  "omit largest",largest,combine(info,q,f,largest)[2])
            print("pair",str(q),f,[(p,float(np.sqrt(a)),float(np.sqrt(b)),float(1-np.sqrt(b/a))) for p,(a,b) in pairs.items()])
    for f,q in caps.items():
        print("minimum",f,str(q),combine(info,q,f)[:4] if q is not None else "unattained")
    # Keep raw derived per-row evidence OUTSIDE checkout, for independent local verification.
    with arg.details.open("w",newline="") as out:
        w=csv.writer(out);w.writerow(["pair","recipient","Brow","Prow","y","joint","flag","flipped_at_min_pos","correction"])
        for (pair,rec),g in info.items():
            q=caps["pos"] or Fraction(1,1)
            k=q.numerator*g["n"]//q.denominator
            flag,p=witness(g["r"],g["f"],g["pc"][k],True)
            for j,e in enumerate(g["rows"]):
                w.writerow([pair,rec,e["Brow"],e["Prow"],e["y"],e["joint_p"],g["f"][j],flag[j],p[j]])
if __name__=="__main__":main()
