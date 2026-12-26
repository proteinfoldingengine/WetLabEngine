"""Coordinator exact corroboration of two public Grok review controls; not Grok's script."""
import sympy as s
from itertools import product
assert __debug__
Z=s.diag(1,-1); X=s.Matrix([[0,1],[1,0]]); O=s.zeros(2); I=s.eye(2); I4=s.eye(4)
D1=s.diag(Z,O)/32; D2=s.diag(O,Z)/32
P=s.diag(1,0,0,1); Q=I4-P
def td(A): return s.simplify(sum(s.Abs(v)*m for v,m in A.eigenvals().items())/2)
def marg(W,A,k):
    T=W*A*W.H
    return s.Matrix(4,4,lambda i,j:s.simplify(sum(T[i*k+a,j*k+a] for a in range(k)))),s.Matrix(k,k,lambda a,b:s.simplify(sum(T[i*k+a,i*k+b] for i in range(4))))
W=s.kronecker_product(P,s.eye(2)[:,0])+s.kronecker_product(Q,s.eye(2)[:,1]); assert W.H*W==I4
for a,b in [(1,0),(0,1),(1,-1),(1,1)]:
    D=a*D1+b*D2; S,R=marg(W,D,2)
    assert S==D and td(R)==s.Rational(abs(a-b),32)
    print("pair-only flag",a,b,"source",td(S),"receiver",td(R))
A=s.diag(2*X,Z)/32; B=s.diag(2*Z,X)/32
P=s.diag((I+X)/2,(I+Z)/2); Q=I4-P
W=s.kronecker_product(P,s.Matrix([1,0]))+s.kronecker_product(Q,s.Matrix([s.Rational(4,5),s.Rational(3,5)])); assert W.H*W==I4
SA,RA=marg(W,A,2); SB,RB=marg(W,B,2)
assert td(SA)==s.Rational(3,32) and td(SB)==s.Rational(3,40) and td(RA)==s.Rational(9,160)
print("weak flag source 1",td(SA),"source 2",td(SB),"receiver 1",td(RA))
print("PASS")
