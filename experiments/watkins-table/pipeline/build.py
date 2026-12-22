"""Codas per cut from the blind labels. Writes out/codas.json (one row per coda) and out/cuts.json."""
import json,csv,pathlib,numpy as np,collections; from rhythm import rhythm
O=pathlib.Path(__file__).parents[1]/'out'; T={r['id']:r for r in csv.DictReader(open(O/'tech.csv'))}; U={r['id']:r for r in csv.DictReader(open(O/'uniq.csv'))}
from labels import read
def gate(l): return bool(l['t'] and len(l['t'])==l['n'] and l['iso']>=1.5 and np.std(l['lv'])<=2.5 and abs((l['t'][0]+l['t'][-1])/2-l['c'])<=.06)
C=[]; pl=[0,0,0]
for m in('short','long'):
    S=read(O/f'eye_{m}_2.txt')
    for r in json.load(open(O/f'measured_{m}.json')):
        for l in r['labels']:
            g=l['t'] if gate(l) else None
            if r['kind']=='plant':
                if r['t'][0]-.1<=l['c']<=r['t'][-1]+.1:
                    pl[0]+=1; pl[1]+=bool(g); pl[2]+=bool(g and len(g)==len(r['t']) and np.abs(np.diff(g)-np.diff(r['t'])).max()<=.01)
                continue
            if r['kind']!='real': continue
            how='clicks' if g else None
            if m=='long' and abs((r['t'][0]+r['t'][-1])/2-l['c'])<=.08 and len(r['t'])==l['n']: g=r['t']; how='finder'
            two=any(abs(l['c']-d[1])<.4 for d in S.get(r['n'],[])); full=l['y']=='y' and not l['e'] and l['n']>=4
            C.append(dict(cut=r['id'],where=m,at=round(r['a']+l['c'],2),n=l['n'],eye=l['y'],cut_off=l['e'],second=two,conf='low' if l['y']=='u' else ('high' if full and two else 'medium' if full or two else 'low'),gaps=g and np.diff(g).round(3).tolist(),how=how))
print('planted: labelled',pl[0],'gap gate passed',pl[1],'all gaps right within 10 ms',pl[2])
# the same coda in overlapping windows of one cut, then in copies of the sound
C.sort(key=lambda c:(c['cut'],c['at'])); K=[]
rank={'high':0,'medium':1,'low':2}
def same(a,b):
    if a['cut']==b['cut']: return abs(a['at']-b['at'])<.35
    return a['cut'][:5]==b['cut'][:5] and a['gaps'] and b['gaps'] and len(a['gaps'])==len(b['gaps'])>=3 and np.abs(np.array(a['gaps'])-b['gaps']).max()<=.005
for c in sorted(C,key=lambda c:(rank[c['conf']],c['gaps'] is None)):
    k=next((k for k in K if same(k,c)),None)
    if k: k['also']=sorted(set(k['also'])|({c['cut']}-{k['cut']}))
    else: K.append(dict(c,also=[]))
for k in K: k['rhythm']=rhythm(k['gaps']) if k['gaps'] else None
K.sort(key=lambda c:(c['cut'],c['at'])); json.dump(K,open(O/'codas.json','w'))
print('labels on real panels',len(C),'different codas',len(K),collections.Counter(k['conf'] for k in K),'with copies',sum(bool(k['also']) for k in K),'gaps',sum(bool(k['gaps']) for k in K))
cuts=collections.Counter(k['cut'] for k in K); print('moments with a coda',len(cuts)); print(collections.Counter(k['cut'][:5] for k in K).most_common(40)); print(collections.Counter(k['rhythm'] for k in K).most_common(20)); print(collections.Counter(k['n'] for k in K))
