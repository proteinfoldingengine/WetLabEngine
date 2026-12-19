"""Exact R27 test of recoverability from retained trace distances."""
import sympy as s
from itertools import combinations
from collections import Counter
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
I,R=s.I,s.Rational
V=s.Matrix([[1]*4,[1,1,I,I],[1,-1,1,-1]])
G=V.H*s.diag(64,3,5)*V
edges=list(combinations(range(4),2))
assert V.rank()==3 and all(G[i,i]==72 for i in range(4))
# Strip the same invertible row scaling from both sides of each operator.
def test(i,j):
    a,b=V[:,i],V[:,j]
    M=144*a*b.H-G[j,i]*(a*a.H+b*b.H)
    return [m.reshape(1,9) for m in [M,M.H]]
def mat(E):return s.Matrix.vstack(*(row for e in E for row in test(*e)))
hist=Counter()
for n in range(1,7):
    for E in combinations(edges,n):
        r=mat(E).rank()
        hist[n,r]+=1
        cycle=n==4 and all(sum(i in e for e in E)==2 for i in range(4))
        assert r==(7 if cycle else min(8,2*n))
        if r<8:
            assert any(mat(E+(e,)).rank()>r for e in edges if e not in E)
for (n,r),num in sorted(hist.items()):
    print(n,"edges, constraint rank",r,":",num,"subsets")
# Verify the pure pair identity in a symbolic two-dimensional eigenbasis.
u,v=s.symbols("u v",real=True)
a,b=s.Matrix([u,v]),s.Matrix([v,u])
F=(u*u+v*v)*a*b.T-u*v*(a*a.T+b*b.T)
assert s.expand(F[0,0])==s.expand(F[1,1])==0
assert s.factor(s.Matrix([[F[0,1],F[1,0]],[F[1,0],F[0,1]]]).det())==s.factor((u*u-v*v)**3*(u*u+v*v))
# Mixed counterexample. Coefficients scaled by 1/72.
p,q,r=map(s.sqrt,[384,1310,30])
B=[s.Matrix(row)/72 for row in [(p,q,r),(p,-q,-r),(-p,q,-r),(-p,-q,r)]]
h=[R(1,8),-R(1,8),0,0]
for i in range(4):
    assert B[i].dot(B[i])<(1-abs(h[i]))**2
for i,j in edges:
    diff=B[i]-B[j]
    assert diff.dot(diff)/4==1-s.expand(G[i,j]*G[j,i])/5184
    assert diff.dot(diff)>(h[i]-h[j])**2
t=R(3,10)
w=B[0]-t*B[1]
d=h[0]-t*h[1]
assert 0<1-t-d and (1-t-d)**2<w.dot(w)<(1-t)**2
print("Six distances preserved. Biased comparison:",(1-t-d)**2,"<",w.dot(w),"<",(1-t)**2)
