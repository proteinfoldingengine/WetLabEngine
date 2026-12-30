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
rows=[]
expected={}
for p,q in [(Q(3,4),Q(7,10)),(Q(3,4),Q(3,4))]:
    B=[tp(v,diag(p,-q)) for v in axes]
    assert all(((J+b)/4).is_positive_definite and b.trace()==0 for b in B)
    F={s:upper(s,B) for s in subsets}
    # Actual dimensions from algebra closure and independent fixed-point tests.
    for a,b in combinations(subsets,2):
        if set(a)&set(b):continue
        space=intersection(F[a],F[b])
        i=exceptional(a,b)
        generators=[J]+([D] if p>q else [])
        if i is not None:
            generators+=[B[i]]+([D*B[i]] if p>q else [])
        assert equal(space,span(generators))
        rows.append(((p,q,key(a,b)),space.cols))
    for a,b in universe:
        expected[p,q,(a,b)]=(2 if p>q else 1)*(2 if exceptional(a,b)!=None else 1)
    for order in permutations(indices):
        for V in (J,U):
            C=[conj(V,B[i]) for i in order]
            if p>q:
                assert all(square_direction(c)==conj(V,D) for c in C)
            else:
                assert all((c*c).expand()==p**2*J for c in C)
            if order[0]<3:
                assert residual(C[1:])==-C[0]
    for b in B:
        assert b*D==D*b and (D*b).trace()==0 and conj(J,b)==b
    assert conj(tp(X,E),D)==D
    assert conj(tp(X,E),B[1])==-B[1]
    assert conj(tp(X,Z),B[0])==B[0] and conj(tp(X,Z),D)==D
    h=Counter(val for (r,s,(a,b)),val in rows if r==p and s==q)
    cut=Counter(val for (r,s,(a,b)),val in rows if r==p and s==q and len(a)+len(b)<4)
    print("p,q",p,q,"dimension:count",sorted(h.items()),"unused target",sorted(cut.items()))
def audit(records):
    assert len(records)==len(dict(records))==len(expected)==50
    assert dict(records)==expected
def reject(label,fn):
    try:fn()
    except AssertionError:print("Rejected",label)
    else:raise RuntimeError(label)
audit(rows)
reject("missing split",lambda:audit(rows[:-1]))
reject("duplicate split",lambda:audit(rows+[rows[0]]))
reject("substitution",lambda:audit([("wrong",1)]+rows[1:]))
reject("wrong dimension",lambda:audit([(rows[0][0],99)]+rows[1:]))
reject("balanced square is directional",lambda:square_direction(B[0]))
reject("no exception at balance",lambda:audit([(k,1 if k[0]==k[1] else n) for k,n in rows]))
print("All 50 spaces match. Permutation, conjugation, residual and sign controls pass.")
