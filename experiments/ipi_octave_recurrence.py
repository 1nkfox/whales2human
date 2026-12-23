from __future__ import annotations
import argparse, csv, hashlib, sys
from datetime import date
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

EXPECTED = '17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856'
REQ = {'Tag','Date','REC','nClicks', *(f'IPI{i}' for i in range(1,41))}
LOW, HIGH = Decimal('1'), Decimal('10')
CLOSE = Decimal('1.05')
OCT_LO, OCT_HI = Decimal('3.61'), Decimal('4.41')

def dec(v):
    try:
        x=Decimal(v.strip())
        return x if x.is_finite() else None
    except (InvalidOperation, AttributeError): return None

MONTHS = {
    'january':1,'jan':1,'ינואר':1,'february':2,'feb':2,'פברואר':2,
    'march':3,'mar':3,'מרץ':3,'april':4,'apr':4,'אפריל':4,
    'may':5,'מאי':5,'june':6,'jun':6,'יוני':6,'july':7,'jul':7,'יולי':7,
    'august':8,'aug':8,'אוגוסט':8,'september':9,'sep':9,'ספטמבר':9,
    'october':10,'oct':10,'אוקטובר':10,'november':11,'nov':11,'נובמבר':11,
    'december':12,'dec':12,'דצמבר':12}
def date_key(s):
    parts=s.strip().replace('/', '-').split('-')
    if len(parts)!=3: raise ValueError(f'unrecognized date: {s!r}')
    if len(parts[0])==4: y,m,d=parts; m=int(m)
    else:
        d,ms,y=parts; m=int(ms) if ms.isdigit() else MONTHS.get(ms.lower())
        if m is None: raise ValueError(f'unrecognized month: {s!r}')
    return date(int(y),int(m),int(d)).isoformat()
def ratio2(o,u,v): return o*o/(u*v)
def close(u,v): return max(u,v)/min(u,v) <= CLOSE
def octave(o,u,v):
    q=ratio2(o,u,v)
    return OCT_LO <= q <= OCT_HI or Decimal(1)/OCT_HI <= q <= Decimal(1)/OCT_LO

def classify(x):
    a,b,c=x
    r=close(a,c) and octave(b,a,c) and not close(a,b) and not close(b,c)
    p1=close(a,b) and octave(c,a,b) and not close(a,c) and not close(b,c)
    p2=close(b,c) and octave(a,b,c) and not close(a,b) and not close(a,c)
    if r: return 'return'
    if p1 or p2: return 'persistent'
    return 'other'

def main():
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
    ap=argparse.ArgumentParser()
    ap.add_argument('csv')
    ap.add_argument('--details', action='store_true')
    args=ap.parse_args()
    p=Path(args.csv)
    h=hashlib.sha256(p.read_bytes()).hexdigest()
    if h != EXPECTED: raise SystemExit(f'input hash mismatch: {h}')
    groups=defaultdict(lambda: defaultdict(Counter))
    classcounts=Counter(); reasons=Counter(); rows=0; coda_scores=0; details=[]
    with p.open(newline='',encoding='utf-8-sig') as f:
        rd=csv.DictReader(f)
        if not REQ.issubset(rd.fieldnames or []): raise SystemExit('missing required columns')
        for rowno,row in enumerate(rd,2):
            rows+=1
            try: n=int(row['nClicks'])
            except Exception: raise SystemExit(f'unparseable nClicks at source row {rowno}')
            if n < 0: raise SystemExit(f'negative nClicks at source row {rowno}')
            vals=[]
            for i in range(1,min(n,40)+1):
                raw=row[f'IPI{i}'].strip()
                x=dec(raw) if raw and raw!='65535' else None
                vals.append(x if x is not None and LOW <= x <= HIGH and x>0 else None)
            counts=Counter()
            for j in range(max(0,len(vals)-2)):
                trip=vals[j:j+3]
                if any(x is None for x in trip):
                    reasons['window invalid slot']+=1
                    if args.details: details.append((rowno,j+1,'invalid'))
                    continue
                label=classify(trip); counts[label]+=1; classcounts[label]+=1
                if args.details: details.append((rowno,j+1,label))
            den=counts['return']+counts['persistent']
            if den:
                coda_scores+=1
                date,tag,rec=date_key(row['Date']),row['Tag'],row['REC']
                groups[date][(tag,rec)]['return'] += counts['return']/den
                groups[date][(tag,rec)]['persistent'] += counts['persistent']/den
                groups[date][(tag,rec)]['codas'] += 1
                groups[date][(tag,rec)]['windows'] += den
    date_rows=[]
    for date,strata in sorted(groups.items()):
        rvals=[v['return']/v['codas'] for v in strata.values()]
        pvals=[v['persistent']/v['codas'] for v in strata.values()]
        date_rows.append((date,sum(rvals)/len(rvals),sum(pvals)/len(pvals),sum(v['windows'] for v in strata.values()),len(strata)))
    mean_r=sum(x[1] for x in date_rows)/len(date_rows) if date_rows else 0
    mean_p=sum(x[2] for x in date_rows)/len(date_rows) if date_rows else 0
    print(f'rows={rows} dates={len(date_rows)} scored_codas={coda_scores} qualifying_windows={classcounts["return"]+classcounts["persistent"]} return={classcounts["return"]} persistent={classcounts["persistent"]} other={classcounts["other"]} invalid={reasons["window invalid slot"]}')
    print(f'equal_date_return={mean_r:.9f} persistent={mean_p:.9f} difference={mean_r-mean_p:.9f}')
    for date,r,pv,w,s in date_rows: print(f'{date} return={r:.9f} persistent={pv:.9f} diff={r-pv:.9f} windows={w} strata={s}')
    if len(date_rows)>1:
        vals=[(sum(x[1] for j,x in enumerate(date_rows) if j!=i)/(len(date_rows)-1), sum(x[2] for j,x in enumerate(date_rows) if j!=i)/(len(date_rows)-1)) for i in range(len(date_rows))]
        print(f'leave_one_date_return={min(x[0] for x in vals):.9f}..{max(x[0] for x in vals):.9f} persistent={min(x[1] for x in vals):.9f}..{max(x[1] for x in vals):.9f}')
    if args.details:
        for rowno,j,label in details: print(f'window,row={rowno},start={j},status={label}')
if __name__=='__main__': main()
