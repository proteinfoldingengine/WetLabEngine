from itertools import combinations, permutations, product
from fractions import Fraction as F
import sympy as S
I=S.I
V=range(4); T=list(combinations(V,3)); signs=[1,-1,1,-1]; O=(F(1),F(0))
def ph(z):
    a,b=S.expand(z).as_real_imag();a,b=F(str(a)),F(str(b));d=abs(a) or abs(b);assert d;return a/d,b/d
def mul(x,y):
    a,b=x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0];d=abs(a) or abs(b);assert d;return a/d,b/d
def inv(x):return x[0],-x[1]
def div(x,y):return mul(x,inv(y))
def prod(xs):
    a=O
    for x in xs:a=mul(a,x)
    return a
def power(x,s):return x if s==1 else inv(x)
def frame(z):return S.Matrix([[1,z],[-S.conjugate(z),1]])
def gram(L):
    n=[(S.conjugate(z)*z+1) for z in L]
    return S.Matrix(4,4,lambda i,j:S.simplify(2*(1+L[j]*S.conjugate(L[i]))*(1+L[i]*S.conjugate(L[j]))/(n[i]*n[j])-1))
def phases(A,B,b):
    C={}
    for i,j in permutations(V,2):
        X=A[j]*A[i].H;Y=B[j]*B[i].H
        if b[0]:X=X.conjugate()
        if b[1]:Y=Y.conjugate()
        C[i,j]=tuple(tuple(div(ph(Y[r,s]),ph(X[r,s])) for s in range(2)) for r in range(2))
    return C
def check(A,B,colors):
    K=[O]*4;flux=O
    for t,s,b in zip(T,signs,colors):
        C=phases(A,B,b);p=lambda i,j:div(C[i,j][0][1],C[i,j][0][0])
        f=prod(C[i,j][0][0] for i,j in zip(t,t[1:]+t[:1]));q=[div(p(i,j),p(i,k)) for i,j,k in zip(t,t[1:]+t[:1],t[2:]+t[:2])]
        assert prod(q)==inv(mul(f,f))
        flux=mul(flux,power(f,s))
        for i,x in zip(t,q):K[i]=mul(K[i],power(x,s))
    assert prod(K)==inv(mul(flux,flux))
    return K,flux
z=[0,-2-2*I,-1,-I];w=[0,-2-2*I,-1,I];A=list(map(frame,z));B=list(map(frame,w));G,H=gram(z),gram(w)
assert G.rank()==H.rank()==3 and G!=H
assert all(-1<G[i,j]<1 and -1<H[i,j]<1 for i,j in combinations(V,2))
colors=[(0,0),(0,0),(1,1),(0,0)]
assert check(A,B,colors)==([O]*4,(-1,0))
assert check(A,B,[(0,0)]*4)==([O]*4,O)
count=0;both=0;negative=0
for c in product(list(product(range(2),repeat=2)),repeat=4):
    K,f=check(A,B,c);count+=1
    if K==[O]*4:
        both+=1;assert f in (O,(-1,0));negative+=f==(-1,0)
for pi in permutations(V):
    c=[colors[T.index(tuple(sorted(pi[i] for i in t)))] for t in T]
    assert check([A[i] for i in pi],[B[i] for i in pi],c)==([O]*4,(-1,0))
# Diagonal SU(2) row gauges on both blocks; conjugation bit is applied after gauge.
# Each p(i,j) receives only source-vertex phase, so endpoint ratios unchanged;
# each a(i,j) receives target/source phases cancelling around each face.
D=[S.diag(u,S.conjugate(u)) for u in [1,I,-1,-I]]
assert check([D[i]*A[i] for i in V],[D[3-i]*B[i] for i in V],colors)==([O]*4,(-1,0))
rho=S.diag(F(3,8),F(3,8),F(1,8),F(1,8))
for a,b in zip(A,B):
    a=a/S.sqrt((a.H*a)[0,0].expand());b=b/S.sqrt((b.H*b)[0,0].expand());u=S.diag(a,b)
    assert S.simplify(u.H*u)==S.eye(4) and S.simplify(u*rho*u.H)==rho
for u in [S.eye(4),S.diag(1,1,I,I)]:assert u*rho*u.H==rho and u.H*u==S.eye(4)
print('Gram ranks',G.rank(),H.rank(),'unequal',G!=H,'g13',G[1,3],H[1,3])
print('endpoint pass, negative boundary flux; uniform positive control')
print('colorings',count,'endpoint passes',both,'negative flux',negative)
print('24 relabelings; row gauge; exact density and inverse controls pass')
