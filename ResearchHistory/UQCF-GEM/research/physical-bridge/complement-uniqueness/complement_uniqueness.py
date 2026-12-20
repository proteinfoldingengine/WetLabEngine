"""Exact controls, Python 3 and SymPy. Run with assertions enabled."""
from sympy import Matrix, I, eye, zeros, diag, trace, Rational as Q, kronecker_product as K, simplify
from itertools import combinations
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=diag(1,-1)
P=[X,Y,Z]
E=eye(2)
def simp(A):return A.applyfunc(lambda x:simplify(x.expand()))
def partial(M,keep):
    def f(i,j,k):return M[2*i+k,2*j+k] if keep==0 else M[2*k+i,2*k+j]
    return Matrix(2,2,lambda i,j:sum(f(i,j,k) for k in range(2)))
def norm2(M):return simplify(trace(M.H*M).expand())
def check(U):
    assert simp(U.H*U)==eye(4)
    maps=[]
    for j in range(2):
        V=U[:,[j,j+2]]
        L=[partial(V*A*V.H,1) for A in P]
        n=sum(map(norm2,L))
        M=V*V.H
        assert n==2*norm2(partial(M,0))-norm2(partial(M,1))
        maps.append(n)
    assert maps[0]==maps[1]
    return maps[0]
# Test the norm identity on 25 exact, generally non-block-diagonal unitaries.
for k in range(1,26):
    B=Matrix(4,4,lambda i,j:(k+i+3*j)**2%11)
    H=B-B.H
    check(simp(diag(1,I,1,-I)*(eye(4)-H)*(eye(4)+H).inv()))
print('25 Cayley unitary checks passed')
p,q=Q(3,4),Q(7,10)
A=P+[-(2*X+3*Y+6*Z)/7]
W=[2,3,6,7]
assert sum((w*a for w,a in zip(W,A)),zeros(2))==zeros(2)
R=[(eye(4)+K(a,diag(p,-q)))/4 for a in A]
F=[w*(E-a)/18 for w,a in zip(W,A)]
assert sum(F,zeros(2))==E
assert all(f.is_positive_semidefinite for f in F)
# Relative rotations, including a half turn derived from the mean direction.
N=sum(A,zeros(2))
for U in [E, (3*E+4*I*X)/5,Z,N/simplify(trace(N*N)/2)**Q(1,2)]:
    V=K(E,diag(1,0))+K(U,diag(0,1))
    assert check(V)==0
    states=[simp(V*r*V.H) for r in R]
    assert all(partial(r,1)==E/2 for r in states)
    L=[partial(r,0) for r in states]
    ratios=[]
    for i,j in combinations(range(4),2):
        d=A[i]-A[j]
        r2=simplify(norm2(L[i]-L[j])*16/((p+q)**2*norm2(d)))
        assert r2>=((p-q)/(p+q))**2
        ratios.append(r2)
    C=simplify(1-sum(trace(f*l) for f,l in zip(F,L)))
    assert (C==(p-q)/2)==(U==E)
    assert C>=(p-q)/2
    assert (len(set(ratios))==1)==(U==E)
    print('Squared ratios',ratios,'C lower bound',C)
# At p=q the swap is an extra constant-marginal case outside the classification.
S=eye(4)[[0,2,1,3],:]
assert check(S)==6
assert all(partial(S*(eye(4)+K(a,p*Z))*S.H/4,1)==E/2 for a in A)
print('Equal-strength exception and all controls passed')
