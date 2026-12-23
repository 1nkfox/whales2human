"""Scores the blind labels against their keys (planted, backward, few clicks, second reader) and recounts the totals from codas.csv, each coda once (recuts.csv says which cuts share sound). No arguments, no downloads."""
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
            q['real first y']+=sum(c[2]=='y' for c in a); q['real first y, second too']+=sum(c[2]=='y' and near(c,b) for c in a); q['real first y, second y']+=sum(c[2]=='y' and near(c,[d for d in b if d[2]=='y']) for c in a); q['real first u']+=sum(c[2]=='u' for c in a); q['real first u, second too']+=sum(c[2]=='u' and near(c,b) for c in a); q['real second any']+=len(b); q['real second only']+=sum(not near(c,a) for c in b)
        if j['kind'] in('few','back'): q[f'{j["kind"]} second any']+=len(b)
    R[f'second reader {m}']=dict(q)
for m in('short','long'):
    r=R[m]; print(m,'panels'); print('  shown',{k:r[k]['panels'] for k in('real','few','back','plant')},'| real panels with a coda',r['real']['with_y'],'| few-click panels with a coda',r['few']['with_y'])
    for db in(18,24): p=r[f'planted {db} dB']; q=R[f'second reader {m}']; print(f'  planted {db} dB: {p["n"]}, reader 1 found {p["any"]} (sure {p["y"]}, count right {p["count_right"]}), reader 2 found {q[f"planted {db} dB found by second"]}')
    q=R[f'second reader {m}']; print('  sure codas of reader 1',q['real first y'],'also marked by reader 2',q['real first y, second too'],'(sure',f'{q["real first y, second y"]})'); t=r['twice seen']; print('  same window backward: sure forward',t['forward y'],'marked again',t['forward y seen backward too'],'same count',t['same count'])
A=list(csv.DictReader(open(O/'codas.csv'))); Q=list(csv.DictReader(open(O/'recuts.csv'))); by={(c['cut'],c['at_seconds']):c for c in A}; bad=[]
for c in A:   # a mark called the same coda must lie within .35 s of its partner on the common clock
    if c['same_as']: k,t=c['same_as'].split('@'); d=by.get((k,t)); bad+=[c] if not d or d['same_as'] or d['stretch']!=c['stretch'] or abs(float(c['stretch_s'])-float(d['stretch_s']))>=.35 else []
print('linked pairs of cuts',len(Q),'| marks',len(A),'sure',sum(c['confidence']!='unsure' for c in A),'| already listed in another cut',sum(bool(c['same_as']) for c in A),'| links of codas that do not hold',len(bad))
m={c:[float(d['at_seconds']) for d in A if d['cut']==c] for c in {d['cut'] for d in A}}; w=[0,0,0]; V=collections.defaultdict(list)
for j in json.load(open(O/'key_long.json')):
    if j['kind']=='real': V[j['id']].append((j['a']+.3,j['a']+j['d']-.3))
for q in Q:   # sound judged twice in two long cuts: does the other cut hold a mark at the same place?
    a,b,s,o=q['a'],q['b'],float(q['speed']),float(q['start'])
    if min(float(q['seconds_a']),float(q['seconds_b']))<15: continue
    for x,y,f,D in((a,b,lambda t:s*t+o,float(q['seconds_b'])),(b,a,lambda t:(t-o)/s,float(q['seconds_a']))):
        for c in A:
            t=f(float(c['at_seconds']))
            if c['cut']==x and c['confidence']!='unsure' and 1<t<D-1: k=any(u<t<v for u,v in V[y]); w[0]+=1; w[1]+=k; w[2]+=k and any(abs(t-u)<.35 for u in m.get(y,[]))
print('sure marks whose sound is also in another long cut',w[0],'shown to the eye there too',w[1],'and marked there',w[2])
C=[c for c in A if c['confidence']!='unsure' and not c['same_as']]; n=collections.Counter(c['cut'][:5] for c in C); cuts={c['stretch'] for c in C}
B=list(csv.DictReader(open(O/'by_tape.csv'))); bad+=[b['tape'] for b in B if n[b['tape']]!=int(b['codas']) or sum(k[:5]==b['tape'] for k in cuts)!=int(b['moments_with_coda'])]
for f in('decade','place','tape'):
    b=list(csv.DictReader(open(O/f'by_{f}.csv'))); s={k:sum(int(r[k]) for r in b) for k in('cuts','moments','moments_with_coda','codas','of_these_high','unsure','note_mentions','both','sound_only')}; print(f,s)
print('different codas',len(C),'in',len(cuts),'different moments; second reader sure',sum(c['second_reader']=='yes' for c in C),'unsure',sum(c['second_reader']=='unsure' for c in C),'; clicks',dict(sorted(collections.Counter(int(c['clicks']) for c in C).items()))); r=collections.Counter(c['rhythm'] for c in C if c['rhythm']); print('rhythm, long cuts:',r.most_common(6),'| 1+1+3 against its mirror 3+1+1:',r['1+1+3'],r['3+1+1'])
print('tape totals agree with codas.csv:',not bad); sys.exit(bool(bad))
