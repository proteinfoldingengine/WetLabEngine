"""Audit the three pinned REPORT.md files in version order. Python 3.10+."""
import hashlib
from itertools import combinations
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError('Enable assertions')
expected = ["9d83d456dbd97b99c3df978289058077b454ce7a","bbafbc935ad017394615756212b045f124cc18c2","6c3c066d54ec87d32648e59734baea377457913d"]


def read(path, digest):
    data = Path(path).read_bytes()
    header = b'blob ' + str(len(data)).encode() + b'\0'
    assert hashlib.sha1(header + data).hexdigest() == digest
    raw = data.decode()
    report = json.JSONDecoder().raw_decode(raw[raw.index('{'):])[0]
    assert report['status']=='VERIFIED' and report['nonunit_witness']=='NOT_CLAIMED'
    return report


def widths(report):
    assert not report['construction_failures']
    distinct = set()
    for item in report['width_checks']:
        ws = tuple(item['widths'])
        r = item['root_target']
        assert 1 <= r <= len(ws) <= 3
        w = max(ws) if r==1 else sum(ws) if r==len(ws) else max(max(ws),(sum(ws)+1)//2)
        assert w==item['minimum_palette']
        distinct.add((ws,r))
    assert len(distinct)==len(report['width_checks'])
    return len(distinct)


def minimum(branches):
    palette = set.union(*branches)
    return next(s for s in range(1,len(palette)+1)
                if any(all(b.intersection(pair) for b in branches)
                       for pair in combinations(palette,s)))


def adverse(start, swaps):
    sets = [set(c) for c in start]
    values = [minimum(sets)]
    for i,x in swaps:
        old, = sets[i]
        assert old != x
        sets[i].add(x)
        values.append(minimum(sets))
        sets[i].remove(old)
        values.append(minimum(sets))
    assert max(abs(u-values[0]) for u in values)==2
    return values


if __name__ == '__main__':
    assert len(sys.argv)==4
    a,b,c = [read(path,h) for path,h in zip(sys.argv[1:],expected)]
    records = a['results']
    assert [r['case'] for r in records]==list(range(2592))
    assert all(r['peaks'] in ([0,0,0],[1,1,1]) for r in records)
    assert len(records)==a['cases']
    assert sum(r['steps'] for r in records)==a['total_moves']==92352
    assert sum(max(r['peaks']) for r in records)==a['cases_with_unit_excursion']==1213
    assert a['root_two_cases']==864 and widths(a)==72
    assert b['cases']==sum([9,27,81,162,324])*2*3*2
    assert widths(b)==172 and b['root_two_cases']==2412
    assert c['records']==256+2507+96+4
    print(json.dumps(dict(
        v51=dict(widths=widths(a), ids=len(records), total=a['total_moves'],
                 peak_one=a['cases_with_unit_excursion'], peak_zero=len(records)-1213,
                 no_steps=sum(not r['steps'] for r in records),
                 longest=max(r['steps'] for r in records)),
        v52=dict(widths=widths(b), directed=b['cases'], reported_moves=b['total_moves'],
                 reported_unit=b['cases_with_unit_excursion']),
        v53=dict(records=c['records'],reported_moves=c['moves'],
                 unsafe_q2=adverse('aabb',[(1,'c'),(3,'d')]),
                 unsafe_q3=adverse('aabc',[(2,'a'),(3,'a')]))), indent=2))
