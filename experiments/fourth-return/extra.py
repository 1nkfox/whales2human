"""Post-score return decompositions, including two ID-ordered catalogues."""
from collections import Counter,defaultdict
import csv
from decimal import Decimal as D
from pathlib import Path
import re
from runpy import run_path
import sys

core = run_path(str(Path(__file__).with_name('run.py')))
analyze = core['analyze']
root = Path(sys.argv[1])
data = core['inputs'](root)
for panel in core['panels']:
    for event in ['end','pair','flat']:
        analyze(data[panel],'main',panel+'-'+event,event=event,detail=True)


def catalogue(path,sha,med):
    core['verified'](path,sha)
    by = defaultdict(list)
    labels = defaultdict(set)
    audit = Counter()
    with path.open(encoding='utf-8-sig') as stream:
        for i,r in enumerate(csv.DictReader(stream),2):
            if len(r['date'])==4:
                audit['year'] += 1
                continue
            prefix,num = re.fullmatch(r'(\D*)(\d+)',r['codanum' if med else 'coda_number']).groups()
            k = r['date'],r['loc'],r['file' if med else 'grpvar'],prefix
            n = int(r['nclicks'])
            g = [D(r[f'ICI{j}'] or 'NaN') for j in range(1,n)]
            by[k].append((int(num),i,g,0,''))
            if not med:
                labels[k].add(r['clan_name'])
    blocks = {}
    backwards = set()
    for k,v in by.items():
        if med and k[2]=='18':
            # Verify the repeated interval vectors before excluding this block.
            ordered = sorted(v)
            assert [r[0] for r in ordered]==list(range(121,149))
            assert [r[2] for r in ordered[:14]]==[r[2] for r in ordered[14:]]
            audit['duplicate-file'] += len(v)
            continue
        if v!=sorted(v):
            backwards.add(k)
        prev = None
        rows = []
        for x in sorted(v):
            assert prev!=x[0]
            if prev is not None and prev+1!=x[0]:
                rows.append((prev+.5,-1,[],0,''))
                audit['breaks'] += 1
            rows.append(x)
            prev = x[0]
        blocks[k] = rows
    label = 'S782M' if med else 'S02'
    print('catalogue',label,audit,'unsorted',len(backwards),'groups',len(blocks))
    subsets = {'all':blocks,'increasing':{k:v for k,v in blocks.items() if k not in backwards}}
    if med:
        subsets['omit22'] = {k:v for k,v in blocks.items() if k[2]!='22'}
    else:
        for clan in sorted(set.union(*labels.values())):
            subsets['omit-'+clan.replace(' ','_')] = {k:v for k,v in blocks.items() if clan not in labels[k]}
    for name,items in subsets.items():
        for event in ['cycle','end','pair','flat']:
            analyze(items,'main',label+'-'+name+'-'+event,event=event,detail=name=='all')


catalogue(root/'med.csv','67148f6eed6d8373755eabe9409941e4fc033d34c365949d3a77897f5ebe2d71',True)
catalogue(root/'pacific_coda_data.csv','96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf',False)
