from itertools import combinations, product, permutations
from fractions import Fraction as F
import sympy as S

# Positive-ray representatives of nonzero Gaussian rationals.
def p(a,b):
    a,b=F(a),F(b); z=abs(a) or abs(b); assert z
    return (a/z,b/z)
O=p(1,0)
def mul(x,y): return p(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def inv(x): return (x[0],-x[1])
def div(x,y): return mul(x,inv(y))
def prod(xs):
    a=O
    for x in xs:a=mul(a,x)
    return a
def ph(z):
    a,b=S.expand(z).as_real_imag();return p(str(a),str(b))
def rot(x,y,z):
    d=1+x*x+y*y+z*z; a=S.Rational(1-x*x-y*y-z*z,d)+S.I*S.Rational(2*x,d); b=S.Rational(2*y,d)+S.I*S.Rational(2*z,d)
    return S.Matrix([[a,b],[-S.conjugate(b),S.conjugate(a)]])
V=range(4); T=list(combinations(V,3)); B=list(product(range(2),repeat=2))
def phases(A,Bb):
    C={}
    for e,h in B:
        for i,j in permutations(V,2):
            X=A[j]*A[i].H; Y=Bb[j]*Bb[i].H
            C[e,h,i,j]=tuple(tuple(div(inv(ph(Y[r,s])) if h else ph(Y[r,s]),inv(ph(X[r,s])) if e else ph(X[r,s])) for s in range(2)) for r in range(2))
    return C
def make(C,colors):
    color=dict(zip(T,colors)); E=lambda i,j,k:color[tuple(sorted((i,j,k)))]
    c={}; good=True
    for i in V:
        j,*rest=[x for x in V if x!=i];c[i,j]=O
        for k in rest:
            b=E(i,j,k); U=C[b+(i,j)]; W=C[b+(i,k)]
            c[i,k]=div(div(W[0][1],W[0][0]),div(U[0][1],U[0][0]))
        for j,k in combinations([x for x in V if x!=i],2):
            b=E(i,j,k);U=C[b+(i,j)];W=C[b+(i,k)]
            good &= div(c[i,j],c[i,k])==div(div(U[0][1],U[0][0]),div(W[0][1],W[0][0]))
    flux={t:prod(C[color[t]+(i,j)][0][0] for i,j in zip(t,t[1:]+t[:1])) for t in T}
    scalar=mul(flux[0,1,2],flux[0,2,3])==mul(flux[0,1,3],flux[1,2,3])
    if not (good and scalar):return good,scalar,None
    R={}
    for i,j in combinations(V,2):
        v=O if i==0 else flux[0,i,j]
        R[i,j]=tuple(tuple(prod((v,inv(c[j,i]) if r else O,c[i,j] if s else O)) for s in range(2)) for r in range(2))
        R[j,i]=tuple(tuple(inv(R[i,j][s][r]) for s in range(2)) for r in range(2))
    return good,scalar,R

def passes(C,R,roles,b):
    nodes=list(product(roles,range(2))); f={nodes[0]:O}
    for _ in nodes:
        for i,s in nodes:
            for j,r in nodes:
                if i!=j and (i,s) in f:
                    q=div(R[i,j][r][s],C[b+(i,j)][r][s]); z=mul(q,f[i,s])
                    if (j,r) in f and f[j,r]!=z:return False
                    f[j,r]=z
    return len(f)==len(nodes)
A=[rot(*v) for v in [(0,0,0),(1,2,3),(2,1,3),(1,3,2)]]
D=[rot(*v) for v in [(0,0,0),(2,3,4),(4,1,2),(3,2,1)]]
for name,L in [('distinct',D),('equal',A),('conjugate',[x.conjugate() for x in A])]:
    C=phases(A,L); counts=[0,0,0,0]; obs=0
    for colors in product(B,repeat=4):
        e,s,R=make(C,colors);counts[2*int(e)+int(s)]+=1
        if R is not None:
            assert all(passes(C,R,t,b) for t,b in zip(T,colors))
            obs+=not any(passes(C,R,tuple(V),b) for b in B)
            # Covariance of reconstructed phase table under all role permutations.
            for order in permutations(V):
                assert all(passes(C,R,tuple(order[i] for i in range(4) if order[i] in t),b) for t,b in zip(T,colors))
    assert counts[3]>=4 and counts[0]+counts[1]+counts[2]+counts[3]==256
    print(name, 'endpoint/flux counts 00,01,10,11:',counts,'constructed obstructions:',obs)
# Abstract phase-array control: every edge rectangle and endpoint passes, but scalar flux fails.
C={(e,h,i,j):((O,O),(O,O)) for e,h in B for i,j in permutations(V,2)}
for b in B:
    z=p(1,1) if b[0] else p(1,-1)
    C[b+(0,1)]=((z,z),(z,z)); C[b+(1,0)]=((inv(z),inv(z)),(inv(z),inv(z)))
e,s,R=make(C,[(0,0),(1,0),(0,0),(0,0)]);assert e and not s and R is None
# Exact same selected density and full invertibility, including identity/silent alternatives.
rho=S.diag(S.Rational(3,8),S.Rational(3,8),S.Rational(1,8),S.Rational(1,8))
for U in [S.diag(a,b) for a,b in zip(A,D)]+[S.eye(4),S.diag(1,1,S.I,S.I)]:
    assert S.simplify(U.H*U)==S.eye(4) and S.simplify(U*rho*U.H)==rho
print('abstract scalar rejection; exact rho and inverse controls pass')
