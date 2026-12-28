"""Coordinator corroboration of exact-version review 8134514780.
Two named Gram matrices only, no sign-pattern campaign."""
from itertools import combinations
import sympy as s
F=s.Rational
W=s.Matrix(5,5,lambda i,j: 1 if i==j else F(1,3))
for i,j,v in [(0,1,F(4,5)),(0,2,F(1,2)),(1,2,F(2,5)),(3,4,F(1,9))]:
    W[i,j]=W[j,i]=v
G0=W.applyfunc(s.sqrt)
I=s.eye(5)
def proj(G,ids):
    V=I[:,ids]
    return V*(V.H*G*V).inv()*V.H*G
for phase in (1,s.I):
    G=G0.copy()
    G[3,4]*=phase
    G[4,3]*=s.conjugate(phase)
    assert all(s.simplify(G[i,j]*s.conjugate(G[i,j])-W[i,j])==0 for i in range(5) for j in range(5))
    minors=[s.simplify(G.extract(ids,ids).det()) for k in range(1,6) for ids in combinations(range(5),k)]
    assert len(minors)==31 and all(x.is_positive for x in minors)
    P=proj(G,[0]); R=proj(G,[3,4]); h=I[:,0]
    # A rank-one projection commutes with R iff the R weight is 0 or 1.
    w=s.simplify((h.H*G*R*h)[0])
    assert w.is_positive and (1-w).is_positive
    barg=s.simplify(G[0,3]*G[3,4]*G[4,0])
    assert barg==s.sympify(phase)/9
    print(f"phase {phase}: 31 positive principal minors, h upper-span weight {w}, triple {barg}, incompatible")
    if phase==1:
        L=proj(G,[0,1]); y=I[:,2]
        q=[s.simplify((y.H*G*E*y)[0]) for E in (P,L-P,I-L)]
        assert q==[F(1,2),0,F(1,2)]
        print("y sectors",q)
# The strict rational proof, not a sharp optimum.
assert F(179,20)**2>80 and F(159,20)**2>F(316,5)
print("strict bound comparisons corroborated; no attainability inferred")
