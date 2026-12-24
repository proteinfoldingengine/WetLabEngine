"""Coordinator recheck of reviewer-specific phase and projective-order controls."""
import sympy as S
from itertools import permutations, combinations
I,w=S.I,(-1+S.I*S.sqrt(3))/2
def simp(x): return S.simplify(S.expand_complex(x))
# Direct Gram construction, without author script or ray coordinates.
N=S.eye(5); P=S.eye(5)
for i,j in combinations(range(5),2):
    N[i,j]=simp((1+w**(j-i))/2) if j<3 else S.Rational(1,2)
    P[i,j]=I/2 if (i,j)==(3,4) else S.Rational(1,2)
    N[j,i]=S.conjugate(N[i,j]); P[j,i]=S.conjugate(P[i,j])
def tri(G,i,j,k): return simp(G[i,j]*G[j,k]*G[k,i])
def sym(G):
    T={(i,j,k):tri(G,i,j,k) for i,j,k in combinations(range(5),3)}
    return [p for p in permutations(range(5)) if all(tri(G,p[i],p[j],p[k])==v for (i,j,k),v in T.items())]
def cycle_order(p):
    q=tuple(range(5))
    for i in range(1,13):
        q=tuple(p[j] for j in q)
        if q==tuple(range(5)):return i
a,b=sym(N),sym(P)
assert len(a)==len(b)==6
assert sorted(cycle_order(p) for p in a)==[1,2,3,3,6,6] # C6, compare S3
assert sorted(cycle_order(p) for p in b)==[1,2,2,2,3,3]
print("N six symmetries, orders 1,2,3,3,6,6; P six symmetries, orders 1,2,2,2,3,3.")
for G in [N,P]:
    assert G.rank()==4
    assert all(simp(G[i,j]*G[j,i])==S.Rational(1,4) for i,j in combinations(range(5),2))
    print("trace of mixture cubed:",simp(S.trace(G**3)/125))
# Two conjugate eta branches and invalid phases; exact equation on real part.
for eta,ok in [((-3+4*I)/5,True),((-3-4*I)/5,True),(1,False),(-1,False),(I,False),(-I,False),(w,False),((3+4*I)/5,False)]:
    val=simp((3+5*eta)*(3+5*S.conjugate(eta))/64)
    assert (val==S.Rational(1,4))==ok
print("Only eta=(-3±4i)/5 in the unit-circle construction can match magnitude; six rejecting controls excluded.")
