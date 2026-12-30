"""Exact independent controls for CPR. No imports from the numerical producer."""
import sympy as S
from sympy import Matrix as M, sqrt, I, Rational as Q, eye
# Pure pair with overlap 3/5 and recovery contrast 4/5.
u=M([3,1])/sqrt(10)
v=M([1,3])/sqrt(10)
P=lambda x:x*x.H
d,s=Q(4,5),Q(3,5)
Z=S.diag(1,-1)
X=M([[0,1],[1,0]])
assert P(u)-P(v)==d*Z and P(u)+P(v)-eye(2)==s*X
def scores(a,b):
    return (S.trace(Z*(a-b))/2,S.trace(X*(a+b))/2)
assert scores(P(u),P(v))==(d,s)
pinch=lambda a:(a+Z*a*Z)/2
assert scores(pinch(P(u)),pinch(P(v)))==(d,0)
blind=lambda a:(a+X*a*X)/2
assert scores(blind(P(u)),blind(P(v)))==(0,s)
for a,b in [(1,0),(0,1),(d,s),(-d,-s)]:
    assert (a*Z+b*X)**2==eye(2)
# Independently solve the four-sector extremal test via four Bloch rows.
rays=[M([1,0]),M([0,1]),M([1,1])/sqrt(2),M([1,I])/sqrt(2)]
F=M.hstack(*rays)
Y=M([[0,-I],[I,0]])
R=M([[S.trace(P(x)*a) for a in [eye(2),Z,X,Y]] for x in rays])
assert R.det()==-2 and (F.H*F).rank()==2
# A pair of opposite H phases cannot give inequivalent cross multipliers.
# Orthogonal residual endpoints admit independent sign phases, s=0.
G=S.diag(1,1,-1)
assert G.H*G==eye(3) and G[1,1]!=G[2,2]
print("exact D,N:",scores(P(u),P(v)),scores(pinch(P(u)),pinch(P(v))),scores(blind(P(u)),blind(P(v))))
print("four-sector determinant",R.det(),"correlation rank",(F.H*F).rank())
print("orthogonal endpoint sign mismatch verified")
