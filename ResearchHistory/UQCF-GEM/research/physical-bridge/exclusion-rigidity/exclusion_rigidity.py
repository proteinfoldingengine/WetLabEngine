"""Exact checks of collective rigidity. Python 3 and SymPy."""
from sympy import Matrix, I, eye, zeros, Rational as Q, trace, simplify, symbols, factor, sqrt
from itertools import product,combinations
def projector(v):return (v*v.H/(v.H*v)[0]).applyfunc(simplify)
def comm(a,b):return a*b-b*a
def gramrank(ms):return Matrix.hstack(*[m.reshape(m.rows*m.cols,1) for m in ms]).rank()
def patterns(vs):
    allset=set(range(len(vs)))
    result={}
    for size in range(len(vs)):
        for S in combinations(allset,size):
            rows=Matrix.vstack(*[vs[i].H for i in S]) if S else zeros(0,vs[0].rows)
            ns=rows.nullspace()
            for t in range(1,16):
                v=sum((x*t**i for i,x in enumerate(ns)),zeros(rows.cols,1))
                if all(simplify((vs[i].H*v)[0])!=0 for i in allset-set(S)):
                    result[frozenset(allset-set(S))]=projector(v)
                    break
            else:
                assert any(all(simplify((vs[i].H*x)[0])==0 for x in ns) for i in allset-set(S))
    return result
vs=[Matrix([1,a,b]) for a,b in product([1,I,(3+4*I)/5],[I,-I])]
rs=list(map(projector,vs))
from sympy import diag, kronecker_product as kron, sqrt
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
U,V=diag(X,0),diag(Y,0)
def clean(m):return m.applyfunc(simplify)
def score(r,d):return simplify(trace(r*d))
ms=[(rs[i]+rs[i+1])/2 for i in [0,2,4]]
assert clean(3*(ms[0]-ms[1]))==U-V
assert clean(15*(ms[2]-ms[0]))==-2*U+4*V
def xy(r):return (score(r,U),score(r,V))
assert all(min(xy(r))>=0 for r in rs)
Es=[]
for j in range(4):
    v=vs[j]
    a=v[:2,:]
    b=v[2]
    L=eye(2).col_join(-a.H/b.conjugate())
    T=eye(2)/2+(-1 if j<2 else 1)*(X-Y)/4
    assert T.is_positive_definite
    e=clean(L*T*L.H/2)
    assert clean(e*v)==zeros(3,1) and e.rank()==2
    assert trace(e)==Q(3,4)
    Es.append(e)
    print('certificate',j+1,'profile',xy(e/trace(e)))
    assert min(xy(e/trace(e)))<0
assert clean(sum(Es,zeros(3)))==eye(3)
assert clean(sum(rs,zeros(3))).is_positive_definite
overlaps=[score(a,b) for a,b in combinations(rs,2)]
print('Pair overlaps squared',sorted(set(overlaps)))
assert min(overlaps)>0 and max(overlaps)<1
pair_bound=sqrt(1/(1-min(overlaps)))
print('Smallest pair-only upper bound',pair_bound)
# Mixed version: strict example that passes every original mixture test.
M=[clean(kron(r,eye(2)/2)) for r in rs]
F=[kron(e,eye(2)) for e in Es]
assert clean(sum(F,zeros(6)))==eye(6)
assert all(clean(f*r)==zeros(6) for f,r in zip(F,M))
alpha=Q(101,100)
assert alpha<pair_bound
cand=[alpha*r+(1-alpha)*eye(6)/6 for r in M]
assert all(trace(t)==1 and score(t,t)<1 for t in cand)
checks=[score(r,t) for r in M for t in cand]
assert min(checks)>0 and max(checks)<1
print('At scale 101/100, original-mixture test range',min(checks),max(checks))
bad=[score(f/trace(f),t) for f,t in zip(F,cand)]
assert bad==[-Q(1,600)]*4
print('Outside tests',bad)
assert sum(score(f,t) for f,t in zip(F,cand))==1-alpha
print('All-offset upper bound 1.')
# At fixed differences a traceless diagonal change is completely invisible
# against every original mixture. Existing outside witnesses detect it.
Z=kron(diag(1,-1,0),eye(2))/100
assert all(score(Z,r)==0 for r in M)
# This diagonal change has zero average on the rank-two certificates.
# Resolve them into vectors within their null planes instead.
w=Matrix([1,-Q(1,2),-I/2])
assert xy(projector(w))==(-Q(2,3),0)
assert (vs[0].H*w)[0]==0
assert score(kron(projector(w),eye(2)/2),M[0]-Z)==-Q(1,200)
print('Fixed differences, unchanged mixture scores, outside expectation',-Q(1,200))
print('PASS')
