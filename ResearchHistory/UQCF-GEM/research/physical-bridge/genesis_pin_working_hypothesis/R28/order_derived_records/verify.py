"""Deterministic author checks for order-derived records; no random search."""
from fractions import Fraction as F
from itertools import permutations
import sympy as s
n=5
W=[[F(1) if i==j else F(1,3) for j in range(n)] for i in range(n)]
for i,j,v in [(0,1,F(4,5)),(0,2,F(1,2)),(1,2,F(2,5)),(3,4,F(1,9))]:
    W[i][j]=W[j][i]=v

# Direct universal shared-witness comparison (higher = more distinct).
def compare(A,i,j):
    return all(A[i][k] <= A[j][k] for k in range(len(A)) if k not in (i,j))
def layers(A):
    return sorted({sum(compare(A,i,j) and not compare(A,j,i) for j in range(len(A)) if j!=i) for i in range(len(A))})
scores=[sum(compare(W,i,j) and not compare(W,j,i) for j in range(n) if j!=i) for i in range(n)]
assert scores==[0,1,2,3,3]
for perm in permutations(range(n)):
    A=[[W[i][j] for j in perm] for i in perm]
    # Independent coordinate sign comparison, no rank sorting supplied.
    for i,j in permutations(range(n),2):
        dif=[A[j][k]-A[i][k] for k in range(n) if k not in (i,j)]
        assert compare(A,i,j)==(min(dif)>=0)==compare(W,perm[i],perm[j])
    assert [sum(compare(A,i,j) and not compare(A,j,i) for j in range(n) if j!=i) for i in range(n)]==[scores[k] for k in perm]
print("all 120 permutations preserve 20 directed comparisons and four classes")
# The auxiliary trace bound is exact, coefficients not physical weights.
t=[1,1,0,3,3]
trace=sum(t)
trace2=sum(t[i]*t[j]*W[i][j] for i in range(n) for j in range(n))
assert (trace,trace2)==(8,F(158,5))
assert (F(8)-F(1,20))**2 > 2*trace2
assert F(179,20)**2 > 80  # 9 - 4 sqrt(5) > 1/20
print("exact bounds: max residual > 1/120; middle > 1/60; inverse error > 1/120")
# Full-rank positive-entry realization (on Hilbert space with Gram G).
G=s.Matrix([[s.sqrt(s.Rational(v.numerator,v.denominator)) for v in row] for row in W])
A=G[:3,:3]; X=G[:3,3:]; B=G[3:,3:]
assert [s.simplify(A[:k,:k].det()) for k in (1,2,3)]==[1,s.Rational(1,5),s.Rational(1,10)]
Schur=s.simplify(B-X.T*A.inv()*X)
assert s.simplify((Schur*s.Matrix([1,-1]))[0])==s.Rational(2,3)
small=s.simplify((Schur*s.Matrix([1,1]))[0])
assert s.simplify(small-(s.Rational(4,3)-2*(13-4*s.sqrt(5)-2*s.sqrt(2))/3))==0
assert small.is_positive
I=s.eye(5)
def proj(ids):
    E=I[:,ids]
    return s.simplify(E*(E.T*G*E).inv()*E.T*G)
P=proj([0]); L=proj([0,1]); R=proj([3,4])
Es=[P,L-P,I-L]
for i,E in enumerate(Es):
    assert s.simplify(E*E-E)==s.zeros(5)
    assert s.simplify(E.T*G-G*E)==s.zeros(5)
    for j,Fj in enumerate(Es):
        if i!=j: assert s.simplify(E*Fj)==s.zeros(5)
assert sum(Es,s.zeros(5))==I
assert s.simplify(P*R-R*P)!=s.zeros(5)
for j in (3,4):
    e=I[:,j]
    q=[s.simplify((e.T*G*E*e)[0]) for E in Es]
    assert q[0]==s.Rational(1,3)
    assert s.simplify(q[1]-(9-4*s.sqrt(5))/3)==0
    assert (q[2]-s.Rational(1,120)).is_positive
    assert s.simplify(sum(q))==1
    assert s.simplify((I-P)*Es[1]-Es[1])==s.zeros(5)
    assert s.simplify((I-P)*Es[2]-Es[2])==s.zeros(5)
print("positive Gram: both b,z occupy three branches; opposite endpoint projections do not commute")
# Delete h or a: order-only bottom pair merges. All weak comparisons tie
# on orthogonal rays, so the same decoder gives no proper nonzero prefix.
for dropped,expected in [(0,[0,2]),(1,[0,2])]:
    ids=[i for i in range(n) if i!=dropped]
    C=[[W[i][j] for j in ids] for i in ids]
    assert layers(C)==expected
assert layers([[F(int(i==j)) for j in range(n)] for i in range(n)])==[0]
print("anchor deletion and orthogonal symmetry: strict singleton prefix lost")
# Stationary identity and coarse/fine retained outcomes: no change assigned.
assert s.simplify(I*G*I-G)==s.zeros(5)
print("identity preserves full Gram; exact retention is static")
