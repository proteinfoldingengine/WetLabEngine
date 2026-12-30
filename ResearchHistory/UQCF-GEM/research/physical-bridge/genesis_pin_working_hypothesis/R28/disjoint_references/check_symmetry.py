"""Exact finite checks for the disjoint reference theorem. Run with assertions."""
from itertools import product,combinations,permutations
from collections import Counter
from sympy import Matrix, eye, diag, zeros, I, Rational as Q, sqrt, kronecker_product as tp

E=eye(2)
J=eye(4)
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=diag(1,-1)
H=-(2*X+3*Y+6*Z)/7
axes=[X,Y,Z,H]
D=tp(E,Z)
U=diag(E,X)*tp((X+Z)/sqrt(2),diag(1,I))
assert U.H*U==J
def flat(a):
    return a.reshape(16,1)
def cols(v):
    return Matrix.hstack(*v)
def span(ms):
    return cols(cols([flat(a) for a in ms]).columnspace())
def equal(A,B):
    return A.cols==B.cols==A.row_join(B).rank()
def conj(V,A):
    return (V*A*V.H).expand()
def square_direction(b):
    c=b*b-(b*b).trace()*J/4
    assert c!=zeros(4)
    return (c/sqrt((c*c).trace()/4)).expand()
def upper(S,B):
    # Close the complex unital algebra by repeated left products.
    # A setwise invariant must be in this algebra by double commutation.
    M=span([J])
    while True:
        vals=[v.reshape(4,4) for v in M.columnspace()]
        L=span(vals+[B[i]*v for i in S for v in vals])
        if L.cols==M.cols:break
        M=L
    if len(S)==2:
        a,b=S
        G=axes[a]+axes[b]
        V=tp(G/sqrt((G*G)[0,0]),E)
        assert (V.H*V).expand()==J
        assert conj(V,B[a])==B[b] and conj(V,B[b])==B[a]
    elif S==(0,1,2):
        V=tp((E-I*(X+Y+Z))/2,E)
        assert (V.H*V).expand()==J
        assert [conj(V,B[k]) for k in S]==[B[1],B[2],B[0]]
    else:
        return M
    moved=cols([flat(conj(V,v)-v) for v in vals])
    return M*cols(moved.nullspace())
def intersection(A,B):
    N=A.row_join(-B).nullspace()
    return A*cols([v[:A.cols,:] for v in N])
def key(a,b):
    return tuple(sorted((tuple(sorted(a)),tuple(sorted(b)))))
indices=range(4)
subsets=[s for k in range(1,4) for s in combinations(indices,k)]
# Independent universe via assigning unused, left, right for each member.
universe={key([i for i in indices if t[i]==1],[i for i in indices if t[i]==2])
          for t in product(range(3),repeat=4) if 1 in t and 2 in t}
assert len(universe)==25
def exceptional(a,b):
    return next((s[0] for s,t in ((a,b),(b,a)) if len(s)==1 and s[0]<3 and len(t)==3),None)
def residual(triple):
    pairs=[(i,j) for i,j in combinations(range(3),2)
           if (triple[i]*triple[j]).trace()==0]
    assert len(pairs)==1
    i,j=pairs[0]
    A,C,H=triple[i],triple[j],triple[3-i-j]
    N=(H*H).trace()
    R=H-((H*A).trace()*A+(H*C).trace()*C)/N
    return (R*sqrt(N/(R*R).trace())).expand()

# Post-review supplement. The three-cycle gave an upper space. At balance
# add the odd transposition and compare with the previous intersection.
q=Q(3,4)
matrices=[tp(a,q*Z) for a in axes]
C=upper((0,1,2),matrices)
W=tp(Z*(X+Y)/sqrt(2),X)
assert (W.H*W).expand()==J
assert [conj(W,m) for m in matrices[:3]]==[matrices[k] for k in (1,0,2)]
moved=cols([flat(conj(W,t)-t) for t in (v.reshape(4,4) for v in C.columnspace())])
F=C*cols(moved.nullspace())
assert C.cols==4 and F.cols==2 and equal(F,span([J,sum(matrices[:3],zeros(4))]))
hub=upper((3,),matrices)
assert equal(intersection(C,hub),span([J]))
assert equal(intersection(F,hub),span([J]))
print("Balanced leaves: cycle bound 4, full fixed space 2. Hub intersection remains scalar.")
