"""Exact checks with Python 3 and SymPy. Run with assertions enabled."""
from sympy import Matrix, eye, I, diag, zeros, trace, sqrt, simplify, Rational as Q
from itertools import combinations
E=eye(2)
Z=diag(E,-E)
P=[Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),diag(1,-1)]
U=[eye(3)[:,j] for j in range(3)]+[Matrix([-2,-3,-6])/7]
w=[2,3,6,7]
v=Matrix([1,-1,-1])
M=(2*eye(3)-v*v.T/3)/sqrt(3)
p,q=Q(3,4),Q(1,4)
def clean(A):return A.applyfunc(simplify)
def sig(u):return sum((x*a for x,a in zip(u,P)),zeros(2))
for T in [eye(3),M]:
    X=[diag(p*sig(u),-q*sig(T*u)) for u in U]
    R=[(eye(4)+x)/4 for x in X]
    F=[b*diag(E-sig(u),E+sig(T*u))/18 for b,u in zip(w,U)]
    H=diag((1-p)*E,(1-q)*E)/4
    assert clean(sum(F,zeros(4)))==eye(4)
    assert all(clean((r-H)*f)==zeros(4) for r,f in zip(R,F))
    assert trace(H)==Q(1,2) and clean(sum((r*f for r,f in zip(R,F)),zeros(4)))==H
    assert all(trace(Z*r)==0 and clean(Z*r-r*Z)==zeros(4) for r in R)
    for u in U:
        assert clean(sig(u)**2)==clean(sig(T*u)**2)==E
    for a,b in combinations(R,2):
        D=a-b
        Y=clean(D**2-trace(D**2)*eye(4)/4)
        assert Y[0,0]>0 and clean(Y-Y[0,0]*Z)==zeros(4)
    for lam in [Q(1,2),Q(1),Q(4,3),Q(3,2),Q(2),Q(21,10)]:
        lo,hi=lam*p-1,1-lam*q
        assert (lo<=hi)==(lam<=2)
        if lo>hi:continue
        for t in {lo,hi,(lo+hi)/2}:
            S=[(eye(4)+t*Z+lam*x)/4 for x in X]
            assert all(trace(s)==1 and trace(Z*s)==t for s in S)
            assert all(clean(S[i]-S[j]-lam*(R[i]-R[j]))==zeros(4) for i,j in combinations(range(4),2))
            assert min(1+t-lam*p,1-t-lam*q)>=0
            assert all(clean(s-lam*(r-H)-diag((1+t-lam*p)*E,(1-t-lam*q)*E)/4)==zeros(4) for s,r in zip(S,R))
            if lam==2:assert t==Q(1,2) and all(clean(s-2*(r-H))==zeros(4) for s,r in zip(S,R))
        if T==eye(3):print('scale',lam,'interval',lo,hi)
    print('Family', 'I' if T==eye(3) else 'M','verified')
print('PASS')
