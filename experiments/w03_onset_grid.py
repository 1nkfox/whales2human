import argparse,csv,random
from collections import defaultdict
from decimal import Decimal

DATES={'106a':'2014-04-16','114b':'2014-04-24','119b':'2014-04-29','061b':'2015-03-02','078a':'2015-03-19','085a':'2015-03-26','090a':'2015-03-31'}
MAX=Decimal('1.500'); NEAR=Decimal('0.250'); WINDOW=Decimal('16')

def dec(s):
    try:return Decimal(s)
    except:return None

def load(path):
    g=defaultdict(list)
    with open(path,newline='',encoding='utf-8-sig') as f:
        for line,r in enumerate(csv.DictReader(f),2):
            rec=r['REC'].strip(); date=next((v for k,v in DATES.items() if k in rec),None)
            if not date:continue
            t,d,n,w=map(dec,(r['TsTo'],r['Duration'],r['nClicks'],r['Whale']))
            if None in (t,d,n,w):continue
            g[rec].append(dict(t=t,end=t+d,n=n,w=w,date=date,line=line))
    for a in g.values():a.sort(key=lambda x:(x['t'],x['line']))
    return g

def evaluate(g,adj=False):
    by=defaultdict(list); counts=defaultdict(lambda:defaultdict(int)); totals=defaultdict(int)
    for rec,rows in g.items():
        ties=defaultdict(int)
        for x in rows:ties[x['t']]+=1
        for i,(a,b) in enumerate(zip(rows,rows[1:])):
            if a['w']==b['w'] or a['n']<2 or b['n']<2:continue
            if abs(a['t']-b['t'])>MAX:continue
            d=a['date'];totals[d]+=1;early=min(a['t'],b['t'])
            if ties[a['t']]>1 or ties[b['t']]>1:counts[d]['tie']+=1;continue
            ha=[x for x in rows if x['w']==a['w'] and x['n']>=2 and early-WINDOW<=x['t']<early and x['end']<=early]
            hb=[x for x in rows if x['w']==b['w'] and x['n']>=2 and early-WINDOW<=x['t']<early and x['end']<=early]
            if len(ha)<2 or len(hb)<2:counts[d]['history']+=1;continue
            pool=[]
            for x in ha:
                for y in hb:
                    if abs(x['t']-y['t'])>MAX:continue
                    if adj and abs(rows.index(x)-rows.index(y))!=1:continue
                    pool.append(abs(x['t']-y['t'])<=NEAR)
            if not pool:counts[d]['pool']+=1;continue
            by[d].append((abs(a['t']-b['t'])<=NEAR,pool))
    dates=sorted(by);obs={d:sum(int(x[0]) for x in by[d])/len(by[d]) for d in dates}
    pseudo={d:sum(sum(p)/len(p) for _,p in by[d])/len(by[d]) for d in dates}
    stat=sum(obs.values())/len(dates) if dates else 0;exp=sum(pseudo.values())/len(dates) if dates else 0
    rng=random.Random(20261223); null=[]
    for _ in range(10000):null.append(sum(sum(rng.choice(p) for _,p in by[d])/len(by[d]) for d in dates)/len(dates) if dates else 0)
    null.sort();loo={d:sum(obs[x]-pseudo[x] for x in dates if x!=d)/(len(dates)-1) for d in dates if len(dates)>1}
    return len(dates),sum(map(len,by.values())),dict(totals),{d:dict(v) for d,v in counts.items()},obs,pseudo,stat,exp,null[9499],loo

def main():
    p=argparse.ArgumentParser();p.add_argument('--s01',required=True);a=p.parse_args();g=load(a.s01)
    for adj in (False,True):
        ndate,n,tot,exc,obs,pseudo,s,e,q,loo=evaluate(g,adj)
        print('adjacency' if adj else 'primary', 'dates',ndate,'eligible',n,'candidates',tot,'excluded',exc)
        print('observed',obs,'pseudo',pseudo,'mean',round(s,9),'pseudo_mean',round(e,9),'difference',round(s-e,9),'null95',round(q,9),'loo',loo)
if __name__=='__main__':main()
