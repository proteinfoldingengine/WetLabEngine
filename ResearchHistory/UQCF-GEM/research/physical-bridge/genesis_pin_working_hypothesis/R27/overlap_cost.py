"""Exact R27 preservation search on four rays and three intersections."""
if not __debug__: raise RuntimeError("Enable assertions")
import sympy as s
from itertools import combinations
I=s.I
V=s.Matrix([[1,1,1,1,0,0,2],[1,1,I,I,0,1,1+I],[1,-1,1,-1,1,0,0]])
G=V.H*s.diag(64,3,5)*V
edges=list(combinations(range(7),2))
def rows(i,j):
    a,b=V[:,i],V[:,j]
    M=2*a*b.H-G[j,i]*(a*a.H/G[i,i]+b*b.H/G[j,j])
    return [(M+M.H).applyfunc(s.expand),(M-M.H).applyfunc(lambda x:s.expand(x/I))]
def realrow(M):
    return tuple([s.re(M[j,j]) for j in range(3)]+[z for j,k in combinations(range(3),2) for z in (s.re(M[j,k]),s.im(M[j,k]))])
p=1009
def mod(x):
    a,b=x.as_numer_denom()
    return int(a)*pow(int(b),-1,p)%p
A=[[tuple(map(mod,realrow(m))) for m in rows(*e)] for e in edges]
def extend(B,v):
    for j,w in B:
        if v[j]:v=tuple((x-v[j]*y)%p for x,y in zip(v,w))
    if not any(v):return B
    j=next(i for i,x in enumerate(v) if x)
    c=pow(v[j],-1,p)
    return B+((j,tuple(x*c%p for x in v)),)
def grow(B,i):
    for v in A[i]:B=extend(B,v)
    return B
flats={}
def rec(B):
    if len(B)==8:return
    kids=[grow(B,i) for i in range(21)]
    k=tuple(i for i,b in enumerate(kids) if b==B)
    if k in flats:return
    flats[k]=len(B)
    for b in kids:
        if b!=B:rec(b)
rec(())
from collections import Counter
print(len(flats),Counter(map(len,flats)))
from functools import lru_cache
allrows=[ [realrow(m) for m in rows(*e)] for e in edges ]
@lru_cache(None)
def scan(k):
    B=s.Matrix([row for i in k for row in allrows[i]])
    for z in B.nullspace():
        Y=s.diag(*list(z[:3]))
        for n,(i,j) in enumerate(combinations(range(3),2)):
            Y[i,j]=(z[3+n*2]+I*z[4+n*2])/2
            Y[j,i]=Y[i,j].conjugate()
        sig=[s.simplify((V[:,i].H*Y*V[:,i])[0]/G[i,i]) for i in range(7)]
        if len(set(sig[:4]))>1:
            return (z.T,sig)
# A nonconstant complementary output requires rank below eight. Every
# modular rank-deficient edge set is contained in a closure enumerated above.
assert s.isprime(p) and len(flats)==2017 and max(map(len,flats))==9
extra={i for i,e in enumerate(edges) if e[1]>=4}
assert max(len(set(k)&extra) for k in flats)==7
for pool,n,count in [(set(range(21)),8,49),(extra,7,1)]:
    keys={u for k in flats for u in combinations([i for i in k if i in pool],n)}
    assert len(keys)==count and all(scan(k) is None for k in keys)
    print('Exact exclusions:',count,'candidate sets of size',n,'in pool',len(pool))
# Independently check the two-effect witnesses via the rank-one branch
# formula. In unscaled coordinates H = D^-1 Y D^-1.
W=s.diag(64,3,5)
def witness(Y,expected):
    assert all((W+sign*Y).is_positive_definite for sign in [1,-1])
    Z=(V.H*Y*V).applyfunc(s.expand)
    sig=[s.simplify(Z[i,i]/G[i,i]) for i in range(7)]
    losses=[]
    for i,j in edges:
        # Equality iff the cross residual vanishes.
        if s.simplify(Z[i,j]-G[i,j]*(sig[i]+sig[j])/2)!=0:
            losses.append((i,j))
    print("Preserved pairs",[e for e in edges if e not in losses])
    counts=(len(losses),sum(j>=4 for i,j in losses))
    print('Loss counts total and extra',counts,'original biases',sig[:4])
    assert counts==expected and len(set(sig[:4]))>1
witness(s.Matrix([[23,12,0],[12,-23,0],[0,0,0]])/24,(14,9))
# A single shared ray need not transmit loss.
S=s.Matrix([[1,1,1,1,1],[0,1,2,0,0],[0,0,0,1,2]])
H=s.diag(0,1,0)
for tri in [(0,1,2),(0,3,4)]:
    assert S[:,tri].rank()==2
    losses=[]
    for i,j in combinations(tri,2):
        a,b=S[:,i],S[:,j]
        assert S[:,[i,j]].rank()==2
        h=(a.dot(H*a)/a.dot(a)+b.dot(H*b)/b.dot(b))/2
        if a.dot(H*b)!=h*a.dot(b):losses.append((i,j))
    print('Triple',tri,'losses',losses)
    assert len(losses)==(3 if tri[1]==1 else 0)
print('PASS')
