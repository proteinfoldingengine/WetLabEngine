"""Coordinator corroboration of reviewer-reported controls; not Grok's own script."""
from sympy import Matrix, I, Rational as R, diag, eye, zeros, sqrt, simplify, trace
assert __debug__
X=Matrix([[0,1],[1,0]]); Y=Matrix([[0,-I],[I,0]]); Z=diag(1,-1)
def d(H):
    return simplify(sum(n*abs(v) for v,n in H.eigenvals().items())/2)
def channel(A, flags):
    n=A.rows
    assert all(simplify((f.H*f)[0])==1 for f in flags)
    N=Matrix(n,n,lambda i,j:simplify(A[i,j]*(flags[j].H*flags[i])[0]))
    M=sum((A[i,i]*f*f.H for i,f in enumerate(flags)),zeros(2)).applyfunc(simplify)
    return N,M
p=Matrix([1,0]); q=Matrix([R(4,5),(9+12*I)/25]); q2=Matrix([R(12,13),R(5,13)])
for T in X,Y:
    a=diag(T/16,0); b=diag(Z/16,0); fs=[p,q,p]
    assert d(channel(a,fs)[0])/d(a)==R(4,5)
    assert d(channel(b,fs)[1])/d(b)==R(3,5)
print("Complex-phase rank-3 flag: source 4/5, receiver 3/5; sharp PASS")
# Different orientation on each block, two unequal weights.
D1=diag(2*X,Z)/32; D2=diag(2*Z,X)/32
# Local Hadamard change of basis on first block only.
H=Matrix([[1,1],[1,-1]])/sqrt(2); U=diag(H,eye(2))
a=U*D2*U.H;b=U*D1*U.H
n,_=channel(a,[p,q,p,q]);_,m=channel(b,[p,q,p,q])
assert d(a)-d(n)==R(3,160) and d(m)==R(9,160)
assert sqrt(51)+sqrt(21)>9
print("Unequal 2:1 block weights: loss 3/160, receiver 9/160, strict aggregate bound PASS")
# rank-3 complex nonorthogonal decomposition
u=X;v=(3*X+4*Y)/5;C=2*X-3*Y+5*Z
pol=lambda A,B:simplify(trace(A*B)/2)
gamma=pol(u,v); V=pol(u,C)*(u-gamma*v)/(1-gamma**2); W=C-V
assert simplify(pol(u,W))==0 and simplify(pol(v,V))==0
print("Complex rank-3 nonorthogonal decomposition PASS")
# multiplicity 2 of involutions, uneven flag tilt
A=diag(X.kronecker_product(eye(2)),0) if hasattr(X,"kronecker_product") else None
from sympy import kronecker_product
A=diag(kronecker_product(X,eye(2)),0);B=diag(kronecker_product(Z,eye(2)),0)
n,_=channel(A,[p,p,Matrix([R(4,5),R(3,5)]),q2,p]); _,m=channel(B,[p,p,Matrix([R(4,5),R(3,5)]),q2,p])
s=d(n)/d(A);r=d(m)/d(B)
assert s==R(56,65) and simplify(r-sqrt(1009)/65)==0
assert simplify(r**2+s**2)==R(829,845)
print("Multiplicity two: s=56/65, receiver=sqrt(1009)/65, strict inequality PASS")
