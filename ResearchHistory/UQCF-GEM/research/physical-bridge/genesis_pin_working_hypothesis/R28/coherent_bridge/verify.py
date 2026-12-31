from itertools import product
import sympy as S
I=S.I; F=S.Rational
E=S.eye(2); p=S.Matrix([1,0]); P=p*p.H
X=S.Matrix([[0,1],[1,0]]); Y=S.Matrix([[0,-I],[I,0]]); Z=S.diag(1,-1)
def eq(a,b):
    d=a-b
    return all(S.expand(x)==0 for x in d) if isinstance(d,S.MatrixBase) else S.expand(d)==0
# Rational unit Bloch vectors, including all six axes and non-real phases.
ns={(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)}
for u,v in product(range(-2,3),repeat=2):
    d=1+u*u+v*v
    ns.add((F(2*u,d),F(2*v,d),F(1-u*u-v*v,d)))
ns=sorted(ns)
checks=0
for s,t in [(0,1),(F(3,5),F(4,5)),(F(4,5),F(3,5)),(1,0)]:
    r=S.Matrix([s,t]); R=r*r.H
    for nx,ny,nz in ns:
        Q=(E+nx*X+ny*Y+nz*Z)/2
        q=E-Q
        z=(r.H*Q*p)[0]; zc=(r.H*q*p)[0]
        w=S.trace(P*Q*R*Q*P); wc=S.trace(P*q*R*q*P)
        k=S.trace(P*Q*R*q*P)
        assert eq(Q*Q,Q) and eq(Q.H,Q)
        assert eq(z,(s*(1+nz)+t*(nx+I*ny))/2)
        assert eq(z+zc,s) and eq(w,S.conjugate(z)*z) and eq(wc,S.conjugate(zc)*zc)
        assert eq(k,S.conjugate(z)*zc) and eq(w+wc+k+S.conjugate(k),s*s)
        assert eq(S.trace(R*Q*P*Q*R),w)
        if t:
            assert (2*S.re(z)-s)**2+(2*S.im(z)/t)**2<=1
        else:
            assert S.im(z)==0 and 0<=S.re(z)<=1
        if not s:
            assert w<=F(1,4) and eq(w,wc) and eq(k,-w)
            C=P*Q-Q*P
            assert eq(S.trace(C.H*C),2*w)
        for U in [X,Z,S.diag(1,I)]:
            A,B,D=[U*M*U.H for M in (P,Q,R)]
            assert eq(S.trace(A*B*D*B*A),w)
        checks+=1
rho=S.diag(3,3,1,1)/8
A=S.diag(P,P); D=S.eye(4)-A
B=S.diag((E+X)/2,(E+Y)/2); Bc=S.eye(4)-B
w=S.trace(rho*A*B*D*B*A); wc=S.trace(rho*A*Bc*D*Bc*A)
k=S.trace(rho*A*B*D*Bc*A)
assert w==wc==F(1,8) and k==-w and S.trace(rho*A*D*A)==0
assert S.trace(rho*A)==S.trace(rho*B)==S.trace(rho*D)==F(1,2)
assert w/S.trace(rho*A)==F(1,4) and w+wc!=0 and w+wc+2*k==0
assert not eq(A*B,B*A) and not eq(D*B,B*D)
for M in [A,B,D]:
    assert eq(S.trace(rho*M),F(1,2)) and eq(M*M,M)
for a,b in product(range(4),repeat=2):
    M=S.zeros(4); M[a,b]=1
    assert eq(S.eye(4)*M*S.eye(4),M)
print('Bloch points',len(ns),'block cases',checks)
print('Orthogonal direct=0 bridge=1/8 complement=1/8 cross=-1/8 normalized=1/4')
print('Ellipse, complementary cancellation, conjugation, reversal, 16 matrix units PASS')
