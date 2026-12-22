"""Scores the blind labels against their keys (planted, backward, few clicks, second reader) and recounts the totals from codas.csv. No arguments, no downloads."""
import csv,json,pathlib,sys,collections
O=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(O)); from labels import read; R={}
for m in('short','long'):
    K=json.load(open(O/f'key_{m}.json')); L=read(O/f'eye_{m}.txt'); r={}
    for k in('real','few','back','plant'):
        P=[j for j in K if j['kind']==k]; r[k]=dict(panels=len(P),with_y=sum(any(c[2]=='y' for c in L.get(j['n'],[])) for j in P),with_any=sum(bool(L.get(j['n'])) for j in P),y=sum(c[2]=='y' for j in P for c in L.get(j['n'],[])),u=sum(c[2]=='u' for j in P for c in L.get(j['n'],[])))
    for db in(18,24):
        P=[j for j in K if j['kind']=='plant' and j['db']==db]; hit=[next((c for c in L.get(j['n'],[]) if j['t'][0]-.1<=c[1]<=j['t'][-1]+.1),None) for j in P]
        r[f'planted {db} dB']=dict(n=len(P),y=sum(bool(h and h[2]=='y') for h in hit),any=sum(bool(h) for h in hit),count_right=sum(bool(h and h[0]==len(j['t'])) for h,j in zip(hit,P)),count_within1=sum(bool(h and abs(h[0]-len(j['t']))<2) for h,j in zip(hit,P)))
    F={(j['id'],j['a']):j for j in K if j['kind']=='real'}; q=collections.Counter()
    for j in K:
        if j['kind']!='back': continue
        f=L.get(F[(j['id'],j['a'])]['n'],[]); b=[(n,j['d']-c,y,e) for n,c,y,e in L.get(j['n'],[])]; q['forward y']+=sum(c[2]=='y' for c in f); q['backward y']+=sum(c[2]=='y' for c in b)
        q['forward y seen backward too']+=sum(c[2]=='y' and any(abs(c[1]-d[1])<.35 for d in b) for c in f)
        q['same count']+=sum(c[2]=='y' and any(abs(c[1]-d[1])<.35 and c[0]==d[0] for d in b) for c in f)
    r['twice seen']=dict(q); R[m]=r
for m in('short','long'):
    K=json.load(open(O/f'key_{m}.json')); L=read(O/f'eye_{m}.txt'); S=read(O/f'eye_{m}_2.txt'); q=collections.Counter()
    for j in K:
        a=L.get(j['n'],[]); b=S.get(j['n'],[]); near=lambda c,z:any(abs(c[1]-d[1])<.4 for d in z)
        if j['kind']=='plant':
            for w,z in(('first',a),('second',b)): q[f'planted {j["db"]} dB found by {w}']+=any(j['t'][0]-.1<=c[1]<=j['t'][-1]+.1 for c in z); q[f'planted {j["db"]} dB found by {w} y']+=any(c[2]=='y' and j['t'][0]-.1<=c[1]<=j['t'][-1]+.1 for c in z)
            q[f'planted {j["db"]} dB']+=1
        if j['kind']=='real':
            q['real first y']+=sum(c[2]=='y' for c in a); q['real first y, second too']+=sum(c[2]=='y' and near(c,b) for c in a); q['real first u']+=sum(c[2]=='u' for c in a); q['real first u, second too']+=sum(c[2]=='u' and near(c,b) for c in a); q['real second any']+=len(b); q['real second only']+=sum(not near(c,a) for c in b)
        if j['kind'] in('few','back'): q[f'{j["kind"]} second any']+=len(b)
    R[f'second reader {m}']=dict(q)
for m in('short','long'):
    r=R[m]; print(m,'panels'); print('  shown',{k:r[k]['panels'] for k in('real','few','back','plant')},'| real panels with a coda',r['real']['with_y'],'| few-click panels with a coda',r['few']['with_y'])
    for db in(18,24): p=r[f'planted {db} dB']; q=R[f'second reader {m}']; print(f'  planted {db} dB: {p["n"]}, reader 1 found {p["any"]} (sure {p["y"]}, count right {p["count_right"]}), reader 2 found {q[f"planted {db} dB found by second"]}')
    q=R[f'second reader {m}']; print('  sure codas of reader 1',q['real first y'],'also marked by reader 2',q['real first y, second too']); t=r['twice seen']; print('  same window backward: sure forward',t['forward y'],'marked again',t['forward y seen backward too'],'same count',t['same count'])
C=[c for c in csv.DictReader(open(O/'codas.csv')) if c['confidence']!='unsure']; n=collections.Counter(c['cut'][:5] for c in C); cuts={c['cut'] for c in C}
B=list(csv.DictReader(open(O/'by_tape.csv'))); bad=[b['tape'] for b in B if n[b['tape']]!=int(b['codas']) or sum(k[:5]==b['tape'] for k in cuts)!=int(b['moments_with_coda'])]
for f in('decade','place','tape'):
    b=list(csv.DictReader(open(O/f'by_{f}.csv'))); s={k:sum(int(r[k]) for r in b) for k in('cuts','moments','moments_with_coda','codas','of_these_high','unsure','note_mentions','both','sound_only')}; print(f,s)
print('codas',len(C),'in',len(cuts),'moments; clicks',dict(sorted(collections.Counter(int(c['clicks']) for c in C).items()))); r=collections.Counter(c['rhythm'] for c in C if c['rhythm']); print('rhythm, long cuts:',r.most_common(6),'| 1+1+3 against its mirror 3+1+1:',r['1+1+3'],r['3+1+1'])
print('tape totals agree with codas.csv:',not bad); sys.exit(bool(bad))
