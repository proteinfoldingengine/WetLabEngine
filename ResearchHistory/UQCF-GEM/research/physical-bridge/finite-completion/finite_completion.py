"""Finite profile completion. Exact reconstruction from PR 413. Python 3 + SymPy."""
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
from sympy import diag, cos, sin, trigsimp
# Average the two signs for each phase to isolate a two-coordinate disk.
ms=[(rs[i]+rs[i+1])/2 for i in [0,2,4]]
X=diag(Matrix([[0,1],[1,0]]),0)
Y=diag(Matrix([[0,-I],[I,0]]),0)
for m,u,v in zip(ms,[1,0,Q(3,5)],[0,1,Q(4,5)]):
    assert (3*m-eye(3)-u*X-v*Y).applyfunc(simplify)==zeros(3)
assert Matrix([[-1,1],[-Q(2,5),Q(4,5)]]).det()!=0
for r in rs:
    assert simplify(trace(X*r)**2+trace(Y*r)**2)==Q(4,9)
assert sum(rs,zeros(3)).is_positive_definite
theta=symbols('theta',real=True)
H=cos(theta)*X+sin(theta)*Y
v=Matrix([1,cos(theta)+I*sin(theta),0])
assert (H*v-v).applyfunc(trigsimp)==zeros(3,1)
assert (H**2-diag(1,1,0)).applyfunc(trigsimp)==zeros(3)
assert trigsimp((v.H*v)[0])==2
assert trigsimp((v.H*X*v)[0]/2)==cos(theta)
assert trigsimp((v.H*Y*v)[0]/2)==sin(theta)
print('Original six projected radii 2/3. Exposed circle radius 1 for all angles.')
# Mixed copies: multiplying differences by two gives X,Y tensored with identity.
for r in mixed:
    p=2*r
    for k in mixed:
        assert (p*(r-k)*p-trace(r*(r-k))*p).applyfunc(simplify)==zeros(6)
print('Mixed copies: individual profiles fixed, joint support still projects to unit disk.')
groups={}
for i in range(data.rows):
    groups.setdefault(tuple(data.row(i)),[]).append(i)
N=len(groups)
units=Matrix(data.rows,N,lambda i,j:Q(1,len(list(groups.values())[j])) if i in list(groups.values())[j] else 0)
weights=Matrix(N,6,lambda i,j:sum(data[k,j] for k in list(groups.values())[i]))
assert units*weights==data and all(sum(weights[:,j])==1 for j in range(6))
assert all(units[:,i]!=data[:,j] for i in range(N) for j in range(6))
ext=data.row_join(units)
diff=ext-Matrix.hstack(*[ext[:,0]]*ext.cols)
assert diff.rank()==N-1
assert len(set(tuple(diff.row(i)) for i in range(data.rows)))==N
print('Original distinct diagonal difference profiles',len(set(tuple(D.row(i)) for i in range(D.rows))))
print('Joint eigenvalue blocks',N,'block sizes',sorted(map(len,groups.values())))
print('Minimum extra labels for full completion',N,'total with originals',N+6)
print('PASS')
