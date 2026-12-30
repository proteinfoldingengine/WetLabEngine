"""Post-design existence example. Exhaust the supplied table, no random search."""
from itertools import combinations, product
from collections import Counter

if not __debug__:
    raise RuntimeError('assertions required')
labels = 'ABCDERT'
rows = []
for a,b,d,e in product((0,1), repeat=4):
    c = a if d else b
    if d==0:
        r,t = (a,0) if b else (1-e,e)
    else:
        r,t = (0,b^e) if a else (1,1)
    assert r == ((25167 >> (a+2*d+4*e+8*c)) & 1)
    assert t == ((22782 >> (b+2*d+4*e+8*c)) & 1)
    rows.append(dict(zip(labels,(a,b,c,d,e,r,t))))
assert all(sum(row[i] for row in rows)==8 for i in labels)
assert Counter((row['R'],row['T']) for row in rows)=={p:4 for p in product((0,1),repeat=2)}


def read(row,ss):
    return tuple(row[i] for i in ss)


def possible(s,j):
    # (1) every source value determines one answer, (2) no conflicting row pair.
    lookup = {}
    for u in rows:
        lookup.setdefault(read(u,s),set()).add(read(u,j))
    first = all(len(v)==1 for v in lookup.values())
    second = all(any(u[i]!=v[i] for i in s) or all(u[i]==v[i] for i in j)
                 for u,v in combinations(rows,2))
    assert first == second
    return first


def minimal(groups):
    return sorted(s for s in groups if not any(set(t)<set(s) for t in groups))


got = {}
count = 0
for i,j in combinations(labels,2):
    rest = [x for x in labels if x not in (i,j)]
    one,two,both = [],[],[]
    for k in range(6):
        for xs in combinations(rest,k):
            s = ''.join(xs)
            if possible(s,i):
                one.append(s)
            if possible(s,j):
                two.append(s)
            if possible(s,i+j):
                both.append(s)
            count += 1
    assert set(both)==set(one)&set(two)
    if both:
        got[i+j]=minimal(both)
        print(i+j, 'joint', minimal(both),'separate',minimal(one),minimal(two))
    if i+j=='RT':
        assert minimal(one)==['ABDE','ACDE'] and minimal(two)==['ABDE','BCDE']
assert got=={'CR':['ABDE','ABDT'],'CT':['ABDE','BDER'],'RT':['ABDE']}
assert count==672
print('PASS.',count,'pair/group choices. All singles fair. RT uniform. 18 pairs have no joint reader.')
