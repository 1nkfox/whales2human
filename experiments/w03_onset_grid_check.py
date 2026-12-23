import csv,sys
from collections import defaultdict
from decimal import Decimal
p=sys.argv[1]
datecodes={'106a':'2014-04-16','114b':'2014-04-24','119b':'2014-04-29','061b':'2015-03-02','078a':'2015-03-19','085a':'2015-03-26','090a':'2015-03-31'}
records=defaultdict(list)
with open(p,newline='',encoding='utf-8-sig') as f:
    for line,row in enumerate(csv.DictReader(f),2):
        rec=row['REC']; day=next((v for k,v in datecodes.items() if k in rec),None)
        if day is None: continue
        try: t=Decimal(row['TsTo']); end=t+Decimal(row['Duration']); n=int(row['nClicks']); role=int(row['Whale'])
        except: continue
        records[rec].append((t,line,role,n,end,day))
for rows in records.values(): rows.sort(key=lambda z:(z[0],z[1]))
for adjacency in (False,True):
    dates=defaultdict(list)
    for rec,rows in records.items():
        cnt=defaultdict(int)
        for z in rows:cnt[z[0]]+=1
        for a,b in zip(rows,rows[1:]):
            ta,_,wa,na,_,day=a; tb,_,wb,nb,_,_=b
            lag=abs(ta-tb)
            if wa==wb or na<2 or nb<2 or lag>Decimal('1.5'):continue
            if cnt[ta]>1 or cnt[tb]>1:continue
            t0=min(ta,tb)
            ah=[z for z in rows if z[2]==wa and z[3]>=2 and t0-16<=z[0]<t0 and z[4]<=t0]
            bh=[z for z in rows if z[2]==wb and z[3]>=2 and t0-16<=z[0]<t0 and z[4]<=t0]
            if len(ah)<2 or len(bh)<2:continue
            pool=[]
            for x in ah:
                for y in bh:
                    if abs(x[0]-y[0])<=Decimal('1.5') and (not adjacency or abs(rows.index(x)-rows.index(y))==1):pool.append(abs(x[0]-y[0])<=Decimal('.25'))
            if pool:dates[day].append((lag<=Decimal('.25'),pool))
    ov=[];pv=[]
    for d in sorted(dates):
        xs=dates[d];ov.append(sum(x[0] for x in xs)/len(xs));pv.append(sum(sum(x[1])/len(x[1]) for x in xs)/len(xs))
    print('adjacency' if adjacency else 'primary', 'dates',len(dates),'pairs',sum(map(len,dates.values())),'obs',sum(ov)/len(ov),'pseudo',sum(pv)/len(pv),'diff',sum(ov)/len(ov)-sum(pv)/len(pv))