"""Exhaustive audit of leaf exchange visibility, pinned v16.53 four-child campaign."""
import sys,hashlib,json
from pathlib import Path
from itertools import permutations,product,combinations
from collections import defaultdict, Counter
if not __debug__:raise RuntimeError("Run with assertions enabled")
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'stock'))
for name,sha in json.loads((root/'pins.json').read_text()).items():
    b=(root/'stock'/name).read_bytes()
    assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==sha
import producer as p,verifier as v
data=p.produce()
report=v.verify(data)
print('Full campaign', report['status'],report['records'],'records',report['moves'],'moves')
assert all(t['identity']==r['identity'] for r,t in zip(data['records'],report['results']))
def rows(raw):return tuple(tuple(j for j,x in enumerate(raw) if x>>i&1) for i in range(1,5))
def orbit(state):return tuple(sorted(state))
views={}
for r,t in zip(data['records'],report['results']):
    if r['identity'][:2]!=['R',2] or r['q']!=[2]:continue
    start=rows(r['start'])
    trace=tuple(v.profile_check(v.Q,2,b)[0] for b in r['path'])
    edits=[]
    for before,after in zip(r['path'],r['path'][1:]):
        j,= [j for j in range(2) if before[j]!=after[j]]
        i=(before[j]^after[j]).bit_length()-1
        edits.append((i,j,after[j]>before[j]))
    # Only the list of gains, without its start, withdrawals or initial snapshot.
    gains=tuple((i,j) for i,j,g in edits if g)
    recovered=tuple(tuple(j for j in range(2) if (i,j) not in gains) for i in range(1,5))
    assert recovered==start
    views[start]={'initial profile':trace[0],'endpoint':rows(r['end']),
        'moves and peak':(t['moves'],t['peak']),'profile after one':trace[1],
        'whole profile history':trace,'unordered next':orbit(rows(r['path'][1])),
        'ordered gain locations and labels':gains}
assert len(views)==50
def code(s):return ''.join('A' if x==(0,) else 'B' if x==(1,) else '*' for x in s)
for k in ['AAAB','BAAA','AABB','ABAB']:
    row=next(t for s,t in views.items() if code(s)==k)
    print(k,row['whole profile history'],row['moves and peak'],code(row['endpoint']),row['ordered gain locations and labels'])
for kind,key in [('leaf permutations',orbit),('global label exchange',lambda s:min(s,tuple(tuple(sorted(1-j for j in cell)) for cell in s)))]:
    groups=defaultdict(list)
    for s in views:groups[key(s)].append(s)
    print(kind,len(groups),'orbits. View / distinct outputs / split orbits / ordered unequal pairs within orbits')
    for name in next(iter(views.values())):
        c=[Counter(views[s][name] for s in g) for g in groups.values()]
        print(name,len(set(t[name] for t in views.values())),sum(len(x)>1 for x in c),sum(sum(x.values())**2-sum(y*y for y in x.values()) for x in c))
# Classification of lawful one-incidence moves, exact profile only. No rates assumed.
def successors(s):
    for i in range(4):
        for new in [(0,),(1,),(0,1)]:
            if abs(len(s[i])-len(new))==1:
                y=s[:i]+(new,)+s[i+1:]
                if y in views:yield y
counts=defaultdict(list)
for s in views:
    counts[orbit(s)].append(Counter(orbit(y) for y in successors(s)))
assert all(all(d==g[0] for d in g) for g in counts.values())
print('Exact menu:',sum(sum(x.values()) for v0 in counts.values() for x in v0),'directed edits. Orbit successor counts invariant.')
# Test whether randomizing only the order can erase a distinction on the visible profile.
for s in views:
    distribution=Counter(views[tuple(s[i] for i in perm)]['whole profile history'] for perm in permutations(range(4)))
    assert sum(distribution.values())==24
    assert all(distribution==Counter(views[tuple(t[i] for i in perm)]["whole profile history"] for perm in permutations(range(4))) for t in views if orbit(t)==orbit(s))
    if code(s)=='AAAB':print('Externally uniform traversal AAAB: counts by first drop',sorted((x.index(1),n) for x,n in distribution.items()))
# Illustrative KL diagnostic. Treat each deterministic classical report as a projective record.
# Code basis AAAB, BAAA. Projectors compress to diag(1,0), diag(0,1).
# Test the error product of a permutation-tagged random-order implementation.
import fractions
F=fractions.Fraction
print('One-step profile-2 indicator, fixed order:',[int(next(t for s,t in views.items() if code(s)==w)['profile after one']==2) for w in ('AAAB','BAAA')])
print('Uniform-order visible probability:',F(3,4),'for either input.')
print('One order-tagged Kraus diagonal product on code:',F(1,24),0)
orders=list(permutations(range(4)))
def response(s,order):return views[tuple(s[i] for i in order)]['whole profile history']
def fingerprint(s):return tuple(response(s,o) for o in orders)
profiles=defaultdict(list)
for s in views:profiles[fingerprint(s)].append(code(s))
print('If all 24 traversal choices are known and queryable, profile fingerprints:',len(profiles),Counter(map(len,profiles.values())))
names={code(s):s for s in views}
a,b=names['AAAB'],names['BAAA']
masks=[(int(response(a,o)[1]==2),int(response(b,o)[1]==2)) for o in orders]
assert masks[0]==(1,0) and [F(sum(m[i] for m in masks),24) for i in (0,1)]==[F(3,4)]*2
print('TV for joint order and first profile:',F(sum(x!=y for x,y in masks),24))
print('TV for joint order and whole profile:',F(sum(response(a,o)!=response(b,o) for o in orders),24))
print('Sizes of single-order profile classes:',sorted(Counter(t['whole profile history'] for t in views.values()).values()))
blind=next(g for g in profiles.values() if len(g)==12)
print('Common profile for all orders, 12 states:',sorted(blind),response(names[blind[0]],orders[0]))
assert set(blind)=={''.join(a) for a in permutations('AB**')}
# An observer who sees only the count of each support type up to a global A/B exchange.
def anonymous(s):
    return min(orbit(s),orbit(tuple(tuple(sorted(1-j for j in cell)) for cell in s)))
def anonymous_path(s):
    path=p.normalize(v.raw_roots(2,s),v.Q,2,[2])
    return tuple(anonymous(rows(r)) for r in path)
assert len(set(anonymous_path(names[t]) for t in blind))==1
print('Fully anonymous support-count paths agree throughout the 12-state class.')
# All-order characterization. A last pair keeps profile 2 exactly when
# both leaves are singletons of opposite colors.
def opposite_edges(s):
    return tuple((i,j) for i,j in combinations(range(4),2) if {s[i],s[j]}=={(0,),(1,)})
for s in views:
    for o in orders:
        m=sum(len(t)==1 for t in s)
        last=[i for i in o if len(s[i])==1][-2:]
        assert (response(s,o)[m-2]==2)==(tuple(sorted(last)) in opposite_edges(s))
        # Relabel and carry the traversal with the leaves.
        permuted=tuple(s[i] for i in o)
        assert response(permuted,tuple(o.index(i) for i in range(4)))==response(s,orders[0])
for s,t in product(views,repeat=2):
    assert (fingerprint(s)==fingerprint(t))==((code(s) in blind and code(t) in blind) or opposite_edges(s)==opposite_edges(t))
print('All-order equivalence theorem and coordinated relabeling control: PASS')
