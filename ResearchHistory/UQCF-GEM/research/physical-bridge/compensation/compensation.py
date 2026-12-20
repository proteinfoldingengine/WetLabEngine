"""Collective compensation checks for PR 415. Python 3 and SymPy."""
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
ratios=[]
print('Pair  distance ratio    original contrast    new contrast    change')
for i,j in pairs:
    a=g(rs,i,j)
    b=g(ss,i,j)
    scale=sqrt((1-score(ss[i],ss[j]))/(1-score(rs[i],rs[j])))
    assert scale>1 and a>0
    ratios.append(scale)
    print(f'{i+1}{j+1}  {float(scale):14.7f} {float(a):17.7f} {float(b):15.7f} {float(b-a):12.7f}')
def G(ts):return simplify(sum(g(ts,i,j) for i,j in pairs))
assert G(rs)==6 and simplify(6-G(ss)-6*sum(score(e,s) for e,s in zip(Es,ss)))==0
assert clean(ss[4]-ss[5]-3*r/(2+r*r)*(rs[4]-rs[5]))==zeros(3)
assert g(ss,4,5)>g(rs,4,5)
print('Pair 56 exact operator expansion',3*r/(2+r*r))
print('Distance increase percent range',float(100*(min(ratios)-1)),float(100*(max(ratios)-1)))
print('Total contrast before',G(rs),'after',G(ss),float(G(ss)))
print('Increased contrasts',sum(int(bool(g(ss,i,j)>g(rs,i,j))) for i,j in pairs))
print('PASS')
