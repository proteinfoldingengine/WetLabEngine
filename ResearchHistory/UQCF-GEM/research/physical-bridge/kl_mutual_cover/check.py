"""Python 3.10+, SymPy. Exact finite checks of the minimum complementary row."""
from pathlib import Path
import sys
from itertools import product
from collections import Counter
import sympy as s
if not __debug__:
    raise RuntimeError('Assertions required')
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'kl_branch_origin'))
from scan import a, replay, show

def audit(p):
    V=set(range(len(p)))
    leaves=V-set(p)-{0}
    rows=a['legal'](p)
    def hull(xs):
        out={0}
        for v in xs:
            while v not in out:
                out.add(v)
                v=p[v]
        return tuple(sorted(out))
    C={r:hull(V-set(r)) for r in rows}
    covers=[]
    tight=[]
    for r in rows:
        assert C[r]==hull(leaves-set(r))
        assert C[C[r]]==hull(leaves.intersection(r))
        assert C[C[C[r]]]==C[r]
        for t in rows:
            valid=set(r)|set(t)==V
            assert valid==(set(C[r])<=set(t))==(set(C[t])<=set(r))
            if not valid:
                continue
            covers.append((r,t))
            mutual=(C[r]==t and C[t]==r)
            assert mutual==(not replay(p,(r,t)))
            if mutual:
                tight.append((r,t))
                assert a["factor"](p,(r,t),(r,t))["steps"]==[]
                assert set(r).intersection(t,leaves)==set()
    assert len(tight)==2**len(leaves)
    return rows,covers,tight,C

counts=Counter()
for _,p in a['shapes'](7):
    rows,covers,tight,C=audit(p)
    counts.update(trees=1,ordered_pairs=len(rows)**2,covers=len(covers),mutual=len(tight))
print(dict(counts))
p=(-1,0,0,1,2)
rows,covers,tight,C=audit(p)
seven=[x for x in covers if sum(map(len,x))==7]
assert (len(covers),len(tight),len(seven))==(25,4,8)
for x in tight:
    assert a['factor'](p,x,x)['steps']==[]
    print('mutual',show(x),'unchanged factor accepted')
assert not set(tight).intersection(seven)
for x in seven:
    out=replay(p,x)
    assert len(out)==1 and out[0] in tight
print('seven: 0 mutual, each has 1 permitted withdrawal to mutual')
# Explicit entangled witness, two row swaps and branch exchange.
def branch(r):
    return tuple(sorted((0,2,1,4,3)[v] for v in r))
def matrix(pairs):
    return s.Matrix(len(rows),len(rows),lambda i,j:int((rows[i],rows[j]) in pairs))
for pairs in (tight,seven):
    M=matrix(pairs)
    assert M==M.T and {(branch(r),branch(t)) for r,t in pairs}==set(pairs)
    rho=M*M.T/len(pairs)
    assert rho.trace()==1
    print('uniform state on',len(pairs),'charts, reduced spectrum',rho.eigenvals())
    if pairs==tight:
        assert rho.eigenvals()=={s.Rational(1,4):4,0:5}
        assert {tuple(C[r] for r in x) for x in tight}==set(tight)
# The two-row incidence predicates for a leaf need not be complementary in all covers.
print('leaf 3 support across covers',sorted(Counter(tuple(int(3 in r) for r in x) for x in covers).items()))
