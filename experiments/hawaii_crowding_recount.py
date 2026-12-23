from pathlib import Path
import csv
rows = list(csv.DictReader(Path('experiments/hawaii-codas-planted.csv').open(newline='', encoding='utf-8')))
levels = (12, 15, 18, 21)
encounters = sorted({r['encounter'] for r in rows})
methods = ('made', 'real')
exposures = ('0-2', '6+')
counts = {}
for r in rows:
    key = (r['encounter'], int(r['level_db_from']), r['how'], r['directions'])
    counts[key] = {k: int(r[k]) for k in ('hidden', 'whole', 'changed', 'other_run')}
assert len(counts) == len(rows)
for row in counts.values():
    assert sum(row[k] for k in ('whole', 'changed', 'other_run')) <= row['hidden']
    assert row['hidden'] - sum(row[k] for k in ('whole', 'changed', 'other_run')) >= 0
metrics = {
    'any_run': lambda r: r['whole'] + r['changed'] + r['other_run'],
    'coda_run': lambda r: r['whole'] + r['changed'],
    'whole': lambda r: r['whole'],
}
results = {m: [] for m in metrics}
for encounter in encounters:
    levels_here = []
    for level in levels:
        keys = [(encounter, level, method, exposure) for method in methods for exposure in exposures]
        if all(k in counts and counts[k]['hidden'] > 0 for k in keys):
            levels_here.append(level)
    if not levels_here:
        continue
    for metric, numerator in metrics.items():
        d = []
        for level in levels_here:
            rlo = counts[(encounter, level, 'real', '0-2')]
            rhi = counts[(encounter, level, 'real', '6+')]
            mlo = counts[(encounter, level, 'made', '0-2')]
            mhi = counts[(encounter, level, 'made', '6+')]
            d.append(numerator(rhi)/rhi['hidden'] - numerator(rlo)/rlo['hidden'] - numerator(mhi)/mhi['hidden'] + numerator(mlo)/mlo['hidden'])
        results[metric].append((encounter, sum(d)/len(d), len(levels_here)))
for metric, vals in results.items():
    print(metric)
    for encounter, value, nlevel in vals:
        print(f'  {encounter}: {value:+.6f}; common levels={nlevel}')
    print(f'  equal-encounter mean={sum(v for _, v, _ in vals)/len(vals):+.6f}')
