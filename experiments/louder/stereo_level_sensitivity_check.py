"""Independent standard-library recount of the private sensitivity table."""
import csv, json, math, pathlib, sys
p=pathlib.Path(sys.argv[1]); report=json.loads((p/'stereo_level_sensitivity.json').read_text(encoding='utf-8'))
with (p/'stereo_level_sensitivity_private.tsv').open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f,delimiter='\t'))
def val(r,k):
    try:return float(r[k])
    except:return math.nan
def estimate(col):
    focal=[r for r in rows if r['focal']=='1']; marks={r['idx']:(any((float(o['on'])<float(r['off']) and float(o['off'])>float(r['on'])) or 0<=float(r['on'])-float(o['off'])<5 for o in rows if o['focal']=='0')) for r in focal}
    diffs=[]
    for r in focal:
        y=val(r,col)
        if not marks[r['idx']] or not math.isfinite(y):continue
        near=[val(q,col) for q in focal if q['idx']!=r['idx'] and not marks[q['idx']] and math.isfinite(val(q,col)) and abs(float(q['on'])-float(r['on']))<60]
        if near:diffs.append(y-sum(near)/len(near))
    return (sum(diffs)/len(diffs) if len(diffs)>=5 else None,len(diffs))
checks=[]
for key,col in [('pooled','pooled_tail'),('ch1','ch1_tail'),('ch2','ch2_tail')]:
    got,n=estimate(col); exp=report['channels'][key]['company_contrast_db']; assert n==report['channels'][key]['marked_n']; assert abs(got-exp)<1e-9; checks.append((key,got,n))
offs=[]
for i,x in enumerate(report['offsets']):
    got,n=estimate(f'offset_{i}'); assert n==x['marked_n']; assert abs(got-x['contrast_db'])<1e-9; offs.append(got)
print('PASS',len(rows),'rows; 3 channel contrasts and 81 offsets independently match (<1e-9 dB); offset range',min(offs),max(offs))
