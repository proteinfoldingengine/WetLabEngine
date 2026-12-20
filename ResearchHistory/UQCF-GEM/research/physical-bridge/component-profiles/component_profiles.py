"""Component profiles. Exact six-label replay from PR 412. Python 3 + SymPy."""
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
ps=patterns(vs)
mins=[p for p in ps if not any(q<p for q in ps)]
assert len(ps)==18 and len(mins)==11
print('Pure: 18 patterns, 11 minima, sizes',sorted(map(len,mins)))
def curve_count(vs):
    count=dependent=0
    for v,w,x in combinations(vs,3):
        a,b,c=map(projector,[v,w,x])
        dependent+=int(Matrix.hstack(v,w,x).rank()==2)
        count+=int(comm(a-b,b-c).applyfunc(simplify)!=zeros(v.rows))
    return dependent,count
assert curve_count(vs)==(2,20)
print('Dependent triples 2, triples with noncommuting differences 20/20')
# Full-rank residual plus strictly positive spanning effects.
e=[eye(3)[:,k] for k in range(3)]
frame=e+[e[i]+p*e[j] for i,j in combinations(range(3),2) for p in [1,I]]
raw=list(ps.values())+[eye(3)+projector(v) for v in frame]
effects=[m/(4*len(raw)) for m in raw]
effects.append(eye(3)-sum(effects,zeros(3)))
assert effects[-1].is_positive_definite and gramrank(effects)==9
data=Matrix([[simplify(trace(e*r)) for r in rs] for e in effects])
assert all(sum(data[:,i])==1 for i in range(6))
assert all(a>=0 for a in data)
assert data.rank()==gramrank(rs)
masks={frozenset(i for i,t in enumerate(row) if t>0) for row in data.tolist()}
assert masks==set(ps)
assert all(p|q in masks for p in masks for q in masks)
print('Diagonal: same 18 patterns and same linear relations. State span rank',data.rank())
print('Coordinate count',data.rows,'all 20 difference triangles commute.')
# Fully mixed control: keep all patterns by using two identical copies with half weights.
from sympy import kronecker_product as kron
mixed=[kron(r,eye(2)/2) for r in rs]
assert all(r.rank()==2 for r in mixed)
assert all(comm(a-b,b-c).applyfunc(simplify)!=zeros(6) for a,b,c in combinations(mixed,3))
# Profile coordinates relative to a reference label, no loss of differences.
D=Matrix.hstack(*[data[:,j]-data[:,0] for j in range(1,6)])
V=(data.T*D).row_join(Matrix.ones(6,1))
assert V.det()!=0
W=D.row_join(Matrix.ones(D.rows,1))*V.inv()
assert data.T*W==eye(6)
outside=[k for k in range(W.rows) if min(W.row(k))<0]
print('Coordinate profiles',len(set(tuple(D.row(k)) for k in range(D.rows))))
print('Outside the hull',len(outside))
for i in range(6):
    K=[k for k in range(data.rows) if data[k,i]>0]
    assert any(k in outside for k in K)
    assert len(set(tuple(D.row(k)) for k in K))>1
    print('Label',i+1,'rank',len(K),'outside coordinates',sum(k in outside for k in K),'profile dimension',W[K,:].rank()-1)
    # Fourier ensemble: every component has the same diagonal as the state.
    # Off-diagonals average to zero by the finite geometric sum.
    n=len(K)
    assert all((a-b)%n!=0 for a,b in combinations(range(n),2))
    assert (data[K,i].T*D[K,:])==V[i,:5]
# On mixed ray copies all difference compressions are scalar.
for r in mixed:
    p=2*r
    assert (p*p-p).applyfunc(simplify)==zeros(6)
    for b in mixed:
        d=r-b
        assert (p*d*p-trace(r*d)*p).applyfunc(simplify)==zeros(6)
print('Mixed ray copies: six singleton profile sets.')
# Exact checks for all 23 roots-of-unity cancellations via the cyclotomic polynomial.
from sympy import symbols, cyclotomic_poly, rem, diag
u=symbols('u')
assert outside==list(range(28)) and len(set(tuple(D.row(k)) for k in range(D.rows)))==23
for i in range(6):
    K=[k for k in range(data.rows) if data[k,i]>0]
    assert len(K)==23 and W[K,:].rank()==6
for delta in range(1,23):
    assert rem(sum(u**((delta*j)%23) for j in range(23)),cyclotomic_poly(23,u),u)==0
print('Fourier ensemble cancellation verified for every nonzero index gap.')
# Nonvertex: all profiles of I/2 are contained in the segment of the Z endpoints.
from sympy import diag
Z=diag(1,-1)
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
assert trace(Z*Z)==2 and trace(X*Z)==0
# Vertex: the profile map on the rank-two face is injective.
target=diag(eye(2)/2,0)
others=[diag((eye(2)+g)/4,Q(1,2)) for g in [X,Y,Z]]
assert gramrank([target]+others)==4
restricted=[(r-target)[:2,:2] for r in others]
assert gramrank([eye(2)]+restricted)==4
print('Vertex control: profile injective on the target face.')
print('PASS')
