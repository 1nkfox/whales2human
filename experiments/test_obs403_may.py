"""Boundary tests and direct source locators for the #890 S04 observation."""
import sys
from pathlib import Path
from decimal import Decimal as D

sys.path.insert(0, str(Path(__file__).resolve().parent))
import obs403_may as audit


def test_edges():
    assert audit.starts([D(0),D('.0003'),D('.0004')]) == [D('.00015'),D('.0004')]
    assert audit.coverage([(1,3),(3,5)],1,4)
    assert not audit.coverage([(1,3),(3,5)],1,5)
    assert not audit.coverage([(1,2),(3,5)],1,4)
    meta = dict(stem='test',duration_s=D(40),n_codas=2)
    first = dict(t0_s=D(0),truth_starts_s=[D('0.2'),D('1.2')],
                 pred_starts_s=[D('.245')])
    second = dict(t0_s=D('2.5'),truth_starts_s=[],pred_starts_s=[D('.7')])
    def anchor():
        return next(audit.targets(meta,[first,second]))
    assert anchor()['cue'] and anchor()['predicted'] and not anchor()['proxy']
    second['pred_starts_s'] = [D('.7001')]
    assert anchor()['strict'] and anchor()['full']
    meta['duration_s'] = D('3.2')
    assert anchor()['file_end'] and not anchor()['full']


def check(folder):
    data = audit.checked(folder,audit.PRIMARY)
    source = {x['win_id']:x for x in data}
    pair = [source['sw143a_Coda_3_c0'+k+'_r0'] for k in ('08','09')]
    t = D('47.1432')
    s = D('47.4914')
    assert all(s-w['t0_s'] in w['truth_starts_s'] for w in pair)
    assert t-pair[0]['t0_s'] in pair[0]['truth_starts_s']
    a,b = [x['t0_s'] for x in pair]
    assert a < t < b < a+3 and b+3 > t+3
    times = [x['t0_s']+v for x in data if x['stem']=='sw143a_Coda_3'
             for v in x['pred_starts_s']]
    assert D('47.1434') in times
    assert min(v for v in times if v > t+D('.045')) == D('52.6398')
    assert t+D('.090') < s < t+3-D('.045')
    for name,expected in [(audit.PRIMARY,(145,87,6,34,8,1)),(audit.CONTROL,(63,38,6,8,2,0))]:
        windows = audit.checked(folder,name)
        stats = audit.checked(folder,audit.MANIFEST)['s04_files']
        rows = []
        for m in stats:
            group = [w for w in windows if w['stem']==m['stem']]
            if group:
                rows.extend(r for r in audit.targets(m,group) if r['cue'])
        full = [r for r in rows if r['full']]
        totals = (len(rows),sum(x['proxy'] for x in rows),sum(x['contradicted'] for x in rows),
                  len(full),sum(x['proxy'] for x in full),sum(x['strict'] for x in full))
        assert totals == expected
        if name == audit.PRIMARY:
            assert sum(x['reference'] for x in full)==sum(x['predicted'] for x in full)==26
            assert [(x['stem'],x['t']) for x in full if x['reference']!=x['predicted']] == [
                ('sw143a_Coda_3',t),('sw143a_Coda_7',D('139.78525'))]


if __name__=='__main__':
    if len(sys.argv)!=2 or not __debug__:
        raise SystemExit('python3 -I experiments/test_obs403_may.py INPUT')
    test_edges()
    check(Path(sys.argv[1]))
    print('Boundary, source-locator and both date checks passed')
