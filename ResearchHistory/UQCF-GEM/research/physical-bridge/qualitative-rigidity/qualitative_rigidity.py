"""Qualitative rigidity checks. Python 3 and SymPy. Inputs from PR 416."""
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
# Use all six original labels, with one positive rank-two witness per label.
Es=[]
for j,v in enumerate(vs):
    a,b=v[:2,:],v[2]
    L=eye(2).col_join(-a.H/b.conjugate())
    T=Q(9,20)*eye(2)+(-1 if j<2 else 1)*(X-Y)/4 if j<4 else eye(2)/10
    E=clean(L*T*L.H/2)
    assert T.is_positive_definite and E.rank()==2 and clean(E*v)==zeros(3,1)
    assert sum(xy(E/trace(E)))<=0
    Es.append(E)
assert clean(sum(Es,zeros(3)))==eye(3)
pairs=list(combinations(range(6),2))
def g(rs,i,j):return score(Es[j]-Es[i],rs[i]-rs[j])
r=Q(21,20)
alts=[Matrix([1,a,r*b]) for a,b in product([(399-40*I)/401,(-40+399*I)/401,(3+4*I)/5],[I,-I])]
ss=[clean(projector(v)) for v in alts]
assert set(patterns(vs))==set(patterns(alts)) and len(patterns(vs))==18
assert all(v==v.H and clean(v*v-v)==zeros(3) and simplify(trace(v))==1 for v in ss)
from sympy import diag
assert gramrank(rs)==6
assert all(sum(xy(r))>=Q(2,3) for r in rs)
# One common coordinate frame. No numerical scores prescribed for alternatives.
for i,j in pairs:
    assert (rs[i]-rs[j]).rank()==2
    assert clean(rs[i]*rs[j])!=zeros(3)
assert Matrix.hstack(*vs[:3]).rank()==3
def normals(i,j):
    return clean(vs[i].H.col_join(vs[j].H)).nullspace()[0]
def silent(r):
    return tuple(k+1 for k,v in enumerate(vs) if simplify((v.H*r)[0])==0)
anchors=list(combinations(range(3),2))
ns=[normals(*p) for p in anchors]
assert Matrix.hstack(*ns).rank()==3
assert list(map(silent,ns))==[(1,2),(1,3,5),(2,3)]
print('Six independent density operators. Three independent normals with silent sets',list(map(silent,ns)))
# Strict original distinction lost in the alternative of PR 416.
i,j=0,1
d=clean(rs[i]-rs[j])
f=clean(ss[i]-ss[j])
w=clean(d-score(d,f)/score(f,f)*f)
# Orthogonal residual is traceless. This particular probe lies outside the original hull.
test=clean(eye(3)/3+w/10)
assert test.is_positive_definite and trace(test)==1
assert sum(xy(test))==0
assert score(test,f)==0 and score(test,d)>0
print('Control preserving all patterns but collapsing an outside distinction:',score(test,d),'to',score(test,f))
# The remaining two selected silences can each be preserved with exact active sets.
def silent_for(ms,n):
    return tuple(k+1 for k,r in enumerate(ms) if simplify((n.H*r*n)[0])==0)
for omit in range(3):
    kept=[p for k,p in enumerate(anchors) if k!=omit]
    common_label=next(iter(set(kept[0])&set(kept[1])))
    alt=[clean((r+rs[common_label])/2) for r in rs]
    assert all(clean(alt[i]-alt[j]-(rs[i]-rs[j])/2)==zeros(3) for i,j in pairs)
    assert all(silent_for(alt,normals(*p))==silent(normals(*p)) for p in kept)
    x,y=anchors[omit]
    assert (alt[x]+alt[y]).rank()==3
print('Each two-silence control: all pair distinctions retained, omitted silence lost.')
print('PASS')
