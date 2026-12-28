import sympy as S
from itertools import permutations
Q=S.Rational
e=[S.eye(5)[:,j] for j in range(5)]
outer=lambda v:v*v.H
I=S.eye(5)
r=e[0]; t=e[1]; plus=outer(e[3]); minus=outer(e[4]); R=I-plus-minus
rays=[e[0],(3*e[0]+4*e[1])/5,(3*e[1]+4*e[2])/5]
contexts=[outer(v) for v in rays]
K=S.Matrix.hstack(r,e[3],e[4])
expected=S.diag(Q(1,2),1,0)
def eq(a,b): return (a-b).applyfunc(S.simplify)==S.zeros(*a.shape)
def comm(a,b): return a*b-b*a
for z in (1,-1,S.I,-S.I):
    v=(r+z*t)/S.sqrt(2)
    for block in [outer(v),R-outer(v)]:
        f=plus+block
        assert eq(f*f,f) and eq(K.H*f*K,expected)
        assert eq(comm(f,R),S.zeros(5))
        assert any(not eq(comm(f,c),S.zeros(5)) for c in contexts)
# Full 8D dilation: H on first two coordinates, A in paired 3D rows.
b=[S.eye(8)[:,j] for j in range(8)]
L=S.Matrix.hstack(*[(b[2+j]+b[5+j])/S.sqrt(2) for j in range(3)],b[0],b[1])
F=S.diag(1,0,1,1,1,0,0,0)
assert eq(L.H*L,I) and eq(F*F,F)
assert eq(L.H*F*L,S.diag(Q(1,2),Q(1,2),Q(1,2),1,0))
for v in rays:
    C=outer(v[:3,0]); lift=S.diag(S.zeros(2),C,C)
    assert eq(lift*lift,lift) and eq(L.H*lift*L,outer(v))
    assert eq(comm(F,lift),S.zeros(8))
# Orthogonal disconnected case: half on r while commuting with all contexts.
rd=(e[0]+e[1])/S.sqrt(2); f=plus+outer(e[0])
assert eq(f*f,f) and S.simplify((rd.H*f*rd)[0])==Q(1,2)
assert all(eq(comm(f,outer(v)),S.zeros(5)) for v in e[:3])
# Actual inherited W singleton graph; all role label permutations preserve it.
W=S.Matrix([[1,Q(4,5),Q(1,2)],[Q(4,5),1,Q(2,5)],[Q(1,2),Q(2,5),1]])
for p in permutations(range(3)):
    w=W.extract(p,p)
    assert all(w[i,j]>0 for i in range(3) for j in range(i+1,3))
print("PASS 8 sharp in-span extensions lose singleton compatibility; exact 8D dilation retains all; disconnected sharp counterexample; W graph invariant")
