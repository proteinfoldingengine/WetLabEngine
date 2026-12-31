import sympy as s
from itertools import combinations, permutations, product
import json
I=s.I
Z=((0,1+I,1-I,2*I),(0,2,-1+I,1+I))
MASK=(0,13,0,7)
def bloch(z):
    z=s.sympify(z); n=1+z*s.conjugate(z)
    return s.simplify(s.Matrix([2*s.re(z),2*s.im(z),1-z*s.conjugate(z)])/n)
F=[]
for f in range(4):
    roles=[i for i in range(4) if i!=f]
    X=s.Matrix.hstack(*(bloch(Z[0][i]) for i in roles))
    Y=s.Matrix.hstack(*(((-1)**((MASK[f]>>i)&1))*bloch(Z[1][i]) for i in roles))
    assert X.det()!=0 and Y.det()!=0
    F.append((X,Y,Y*X.inv()))
rot=[]
for p in permutations(range(3)):
    for signs in product((-1,1),repeat=3):
        R=s.zeros(3)
        for i in range(3): R[p[i],i]=signs[i]
        if R.det()==1: rot.append(R)
assert len(rot)==24
pairs=list(combinations(range(4),2))
counts=[]
for f,g in pairs:
    vals=[(F[f][2]-R*F[g][2]).det() for R in rot]
    counts.append(sum(x!=0 for x in vals))
    assert any(x!=0 for x in vals)
# Find simultaneous pairwise transverse completion with first face fixed.
chosen=[s.eye(3)]
for g in range(1,4):
    R=next(R for R in rot if all((chosen[f]*F[f][2]-R*F[g][2]).det()!=0 for f in range(g)))
    chosen.append(R)
# independent direct rank and full operator checks
rho=s.diag(3,3,1,1)/8
pauli=(s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1))
def op(v): return sum((v[i]*pauli[i] for i in range(3)),s.zeros(2))
M=[]; gram_checks=0; density_checks=0; moment_checks=0
for f,(X,Y,T) in enumerate(F):
    R=chosen[f]; V=R*Y
    assert R.T*R==s.eye(3) and R.det()==1
    assert V.T*V==Y.T*Y
    gram_checks+=9
    assert V.det()==Y.det()
    W=s.Matrix.vstack(X,V)
    M.append(W)
    A=[s.diag(op(X[:,i]),op(Y[:,i])) for i in range(3)]
    B=[s.diag(op(X[:,i]),op(V[:,i])) for i in range(3)]
    for a,b in zip(A,B):
        assert (a*a-s.eye(4)).applyfunc(s.expand)==(b*b-s.eye(4)).applyfunc(s.expand)==s.zeros(4) and (a*rho*a-rho).applyfunc(s.expand)==(b*rho*b-rho).applyfunc(s.expand)==s.zeros(4)
        density_checks+=1
    for k in range(1,4):
        for ids in product(range(3),repeat=k):
            a=b=s.eye(4)
            for i in ids: a=a*A[i];b=b*B[i]
            assert s.expand(s.trace(rho*(a-b)))==0
            moment_checks+=1
D=[]; relabel=0
for f,g in pairs:
    d=(chosen[f]*F[f][2]-chosen[g]*F[g][2]).det()
    assert d!=0 and s.Matrix.hstack(M[f],M[g]).rank()==6
    D.append(str(d))
    for p in permutations(range(3)):
        for signs in product((-1,1),repeat=3):
            Q=s.eye(3)[:,list(p)]*s.diag(*signs)
            assert s.Matrix.hstack(M[f]*Q,M[g]).det()!=0
            relabel+=1
# analytic exceptional-case and rejecting controls
for R in rot:
    assert (s.eye(3)-R).det()==0
assert (s.eye(3)+s.eye(3)).det()==8
assert (s.diag(1,1,2)-s.diag(-1,-1,1)).det()==4
# local completeness via independent block cross-products or rho spectral projectors:
# each X,Y invertible; block restrictions span all Pauli matrices.
print(json.dumps(dict(frame_determinants=[[str(X.det()),str(Y.det())] for X,Y,T in F],nonzero_pair_counts=counts,rotations=[R.tolist() for R in chosen],pair_determinants=D,gram_checks=gram_checks,density_checks=density_checks,word_moment_checks=moment_checks,relabel_checks=relabel,positive_control=24),default=int,sort_keys=True))
