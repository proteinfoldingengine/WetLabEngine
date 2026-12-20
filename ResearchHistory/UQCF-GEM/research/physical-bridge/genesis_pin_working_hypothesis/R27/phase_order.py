"""Exact support and marginal checks for R27. Run with assertions enabled."""
from itertools import product, combinations
from math import prod
import contextlib,io
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from overlap_phase import patterns
cube=list(product((-1,1),repeat=4))
allowed={(a,-b,c,-d) for a,b,c,d in patterns}
assert set(cube)-allowed=={(-1,)*4,(1,)*4}
odd={x for x in cube if prod(x)==-1}
balanced=allowed-odd
assert len(odd)==8 and len(balanced)==6
def projection(x,J):
    return tuple(x[j] for j in J)
pairs=list(combinations(range(4),2))
triples=list(combinations(range(4),3))
rows=[]
for J in triples:
    cells=list(product((-1,1),repeat=3))
    counts=[sum(projection(x,J)==t for x in allowed) for t in cells]
    assert sorted(counts)==[1,1]+[2]*6
    rows.extend([[int(projection(x,J)==t) for x in cube] for t in cells])
    print("Triple",J,"completion counts",counts)
M=s.Matrix(rows)
par=s.Matrix([prod(x) for x in cube])
assert M.rank()==15 and M*par==s.zeros(32,1)
assert M[:,[i for i,x in enumerate(cube) if x in allowed]].rank()==14
print("Triple marginal matrix ranks on cube and allowed support: 15, 14")
def scores(x):
    return [x[i]*x[j] for i,j in pairs]+[prod(x)]
for x in cube:
    assert 1+sum(scores(x))==8*int(x not in allowed)
    assert (sum(x)**2<=4)==(x in allowed)
assert [sum(scores(x)[i] for x in allowed) for i in range(7)]==[-2]*7
print("Uniform allowed law: all seven raw moments = -1/7")
b=s.symbols("b",real=True)
P={x:(b/6 if x in balanced else (1-b)/8 if x in odd else 0) for x in cube}
def mean(f):
    return s.simplify(sum(P[x]*f(x) for x in cube))
assert mean(lambda x:1)==1
for i,j in pairs:
    assert mean(lambda x:x[i])==0
    assert mean(lambda x:x[i]*x[j])==-b/3
assert mean(prod)==2*b-1
k4=mean(prod)-3*(b/3)**2
assert s.simplify(k4.subs(b,3-s.sqrt(6)))==0
print("Full-support zeros: raw parity at b=1/2, cumulant at b=3-sqrt(6)")
# Same triple statistics on the full cube. Verify every possible nonempty support.
total=positive=0
for mask in range(1,1<<14):
    support={x for i,x in enumerate(sorted(allowed)) if mask>>i&1}
    all_triples=all(len({projection(x,J) for x in support})==8 for J in triples)
    assert all_triples==(odd<=support)
    total+=1
    positive+=all_triples
assert (total,positive)==(16383,64)
print("Supports tested",total,"with complete triple projections",positive)
a=s.Rational(1,16)
p=s.Matrix([s.Rational(1,8) if x in odd else 0 for x in cube])
assert p+a*par==s.ones(16,1)/16
assert M*p==M*s.ones(16,1)/16
print("Odd-law control: identical triples to uniform cube, entropy gap 1 bit")
print("PASS")
