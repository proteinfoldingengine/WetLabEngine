"""Exact comparisons for five and six qutrit states. Python 3 and SymPy."""
from sympy import Matrix, I, eye, zeros, diag, Rational as Q, sqrt, trace, simplify, kronecker_product as kron
from itertools import combinations
def clean(A):return A.applyfunc(simplify)
def col(A):return A.reshape(9,1)
def pauli(x,y,z):return Matrix([[z,x-I*y,0],[x+I*y,-z,0],[0,0,0]])
def norm(A):
    # Half trace norm equals spectral radius for traceless Hermitian 3 by 3.
    assert A.H==A and trace(A)==0
    return max(abs(simplify(x)) for x in A.eigenvals())
def commdim(D):
    return 9-Matrix.vstack(*(kron(x,eye(3))-kron(eye(3),x.T) for x in D)).rank()
a=sqrt(2)
base=[pauli(a,0,0),pauli(0,a,0),pauli(-a,0,0),pauli(sqrt(15)/2,0,Q(1,2))]
A=diag(1,1,-2)
B=Matrix([[-1,0,-a],[0,1,0],[-a,0,0]])
P=diag(0,0,1)
assert A.charpoly().all_coeffs()==B.charpoly().all_coeffs()
assert Matrix.hstack(*(col(x-base[0]) for x in base[1:])).rank()==3
assert clean(B*P-P*B)!=zeros(3)
for n in [5,6]:
    common=base+([pauli(0,-a,0)] if n==6 else [])
    fam=[]
    for F in [A,B]:
        R=[eye(3)/3+x/12 for x in common+[F]]
        assert all(r.is_positive_definite and r.H==r and trace(r)==1 for r in R)
        V=Matrix.hstack(*(col(r) for r in R))
        assert V.rank()==5
        if n==6:assert V*Matrix([1,-1,1,0,-1,0])==zeros(9,1)
        D=[r-R[0] for r in R[1:]]
        assert commdim(D)==(2 if F==A else 1)
        assert all(trace(P*r)==Q(1,3) for r in R[:-1])
        assert trace(P*R[-1])==(Q(1,6) if F==A else Q(1,3))
        assert Matrix.hstack(*(col(clean(x*x-trace(x*x)*eye(3)/3)) for x in D)).rank()>1
        fam.append(R)
    for r,s in zip(*fam):
        assert r.charpoly().all_coeffs()==s.charpoly().all_coeffs()
    for i,j in combinations(range(n),2):
        L=[norm(clean(12*(r[i]-r[j]))) for r in fam]
        assert simplify(L[0]-L[1])==0 and L[0]>0
        if j==n-1:assert simplify(L[0]-(3 if i==3 else 1+a))==0
    print(n,'states. All',n*(n-1)//2,'pair distances and all spectra match. Span rank 5.')
    print('Last e3 weight A=1/6, B=1/3. Common first weights 1/3. Commutant dimensions 2,1.')
print('PASS')
