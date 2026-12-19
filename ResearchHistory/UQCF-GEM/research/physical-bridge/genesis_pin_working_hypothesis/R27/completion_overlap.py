"""R27 phase completions. Exact checks, no floating point arithmetic."""
from itertools import combinations, product
from collections import Counter
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
V=range(4)
E=list(combinations(V,2))
A=s.Matrix([[8,s.sqrt(3)*a,s.sqrt(5)*b] for a,b in product((1,s.I),(1,-1))]).T
G=s.expand(A.H*A)
# Rephasing makes the first row positive. Every real Gram is now one of eight.
W=s.Matrix(4,4,lambda i,j:s.sqrt(s.expand(G[i,j]*G[j,i])))
for sig in product((-1,1),repeat=3):
    M=W.copy()
    for (i,j),t in zip(E[3:],sig):
        M[i,j]=M[j,i]=t*W[i,j]
    d=s.expand(M.det())
    assert d!=0 and s.simplify(d**2)>0
    print('Real gauge',sig,'determinant',d)
# Algebraic bridge. a,b are squared norms, u is the inner product.
a,b,p,q=s.symbols('a b p q',real=True)
u=p+s.I*q
assert s.expand(s.im(u*(b+s.conjugate(u))*(a+s.conjugate(u))))==s.expand(q*(a*b-p*p-q*q))
def analyze(sig):
    rules=[]
    for i in V:
        inc={e:(1 if i==e[0] else -1)*v for e,v in zip(E,sig) if i in e and v}
        if inc and set(inc.values())!={1,-1}:
            return None
        for e,t in inc.items():
            if list(inc.values()).count(t)==1:
                rules.append((i,e))
    chains=[(i,e,j,g) for i,e in rules for j,g in rules if i!=j and j in e and g!=e]
    return len(set(e for i,e in rules)),len(chains)
table=Counter()
for sig in product((-1,0,1),repeat=6):
    if not any(sig):
        continue
    r=analyze(sig)
    if r is None:
        continue
    forced,chains=r
    assert forced>=3 and chains>=2
    table[sum(map(abs,sig)),forced,chains]+=1
assert sum(table.values())==74
print('Active edges, distinct locally forced edges, ordered chains -> count')
for key,n in sorted(table.items()):
    print(key,n)
# Actual quartet with dependence-scaled columns.
B=A*s.diag(1,-1,-1,1)
assert B*s.ones(4,1)==s.zeros(3,1) and B.rank()==3
J=s.expand(B.H*B).applyfunc(s.im)
assert J*s.ones(4,1)==s.zeros(4,1)
for i,j in E:
    k,l=sorted(set(V)-{i,j})
    x,y=B[:,i],B[:,j]
    w=x+y
    assert w==-B[:,k]-B[:,l]
    inner=lambda x,y:s.expand((x.H*y)[0])
    triangle=s.expand(inner(x,y)*inner(y,w)*inner(w,x))
    det=s.expand(inner(x,x)*inner(y,y)-inner(x,y)*inner(y,x))
    assert det>0 and s.im(triangle)==det*J[i,j]
sig=tuple(int(s.sign(J[i,j])) for i,j in E)
print('Archive in 01 02 03 12 13 23 order',tuple(J[i,j] for i,j in E))
print('Archive forced count and chains',analyze(sig))
assert analyze(sig)==(4,8)
assert len([v for v in product((-1,0,1),repeat=6) if tuple(map(abs,v))==tuple(map(abs,sig)) and analyze(v)])==2
# Local rank-three manifold. Coordinate angles multiply upper entries by exp(i theta).
H=s.expand(B.H*B)
one=s.ones(4,1)
cof=H[:3,:3].det().expand()
assert cof>0 and s.simplify(H.adjugate()-cof*s.ones(4))==s.zeros(4)
def tangent(i,j):
    D=s.zeros(4)
    D[i,j]=s.I*H[i,j]
    D[j,i]=s.conjugate(D[i,j])
    return D.applyfunc(s.expand)
assert sum(tangent(0,2))==6
columns=[]
for i,j in [(0,1),(2,3)]:
    D=tangent(i,j)
    assert sum(D)==0
    w=s.simplify(-H[:3,:3].inv()*(D*one)[:3,:])
    L=s.diag(*list(w),0)
    assert s.simplify(H*L*one+D*one)==s.zeros(4,1)
    dJ=s.expand(L.H*H+H*L+D).applyfunc(s.im)
    columns.append([dJ[0,1],dJ[2,3]])
jac=s.Matrix(columns).T
print("Jacobian",jac,"det",jac.det(),"cofactor",cof)
assert jac.det()!=0
for a,b in product((-1,1),repeat=2):
    assert analyze((a,*sig[1:5],b))==(3,2)
for i,j,k in combinations(V,3):
    assert s.im(s.expand(H[i,j]*H[j,k]*H[k,i]))!=0
print("PASS")
