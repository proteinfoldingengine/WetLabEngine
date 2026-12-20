"""Python 3 + SymPy. Exact six-label and three-label controls."""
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
# Triple of pure states approaching one ray. Curvature persists at every positive scale.
s,t=symbols('s t',positive=True)
a,b,c=[projector(Matrix([1,x])) for x in [0,s,-s]]
m=a-(1-t)*b-t*c
f2=factor(trace(m*m)/2)
assert simplify(f2-s*s*(s*s+(1-2*t)**2)/(1+s*s)**2)==0
print('Strict curve with arbitrarily small overall scale. Squared distance',f2)
print('PASS')
