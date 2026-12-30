"""Boundary check using rational points on the relative phase circle."""
from fractions import Fraction as F

# Normalized basis directions for a Hermitian off-diagonal matrix.
# U_z = diag(z I2, I2) commutes with all four matrices in sector order.
# Conjugation multiplies the off-diagonal block by z.
def multiply(z,w):
    a,b=z
    c,d=w
    return (a*c-b*d, a*d+b*c)
one=(1,0)
minus=(-1,0)
quarter=(0,1)
grid={one,minus,quarter,(0,-1)}
extra=(F(3,5),F(4,5))
assert all(a*a+b*b==1 for a,b in grid|{extra})
assert {multiply(minus,v) for v in grid}==grid
assert all(multiply(minus,v)!=v for v in grid)
assert not {multiply(extra,v) for v in grid}&grid
# The full orbit from the same block is stable, and C reverses each member.
for j in range(-20,21):
    v=(F(1-j*j,1+j*j),F(2*j,1+j*j))
    a,b=multiply(extra,v)
    assert a*a+b*b==1 and multiply(minus,v)==(-v[0],-v[1])
print('four phases survive the involution alone')
print('the rational phase (3/5,4/5) moves all four outside the proposed record')
print('41 rational points remain unit and are reversed by the involution')

# Grok's antiunitary limit at balance, independently checked by the coordinator.
import sympy as s
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-s.I],[s.I,0]])
Z=s.diag(1,-1)
k=s.kronecker_product
K=k(Y,X)
def anti(M):
    return K*M.conjugate()*K.H
D=k(s.eye(2),Z)
S=[k(q,Z) for q in (X,Y,Z,-(2*X+3*Y+6*Z)/7)]
assert all(anti(x)==x for x in S)
assert S[0]*S[1]*S[2]==s.I*D and anti(D)==-D
assert anti((s.eye(4)+D)/2)==(s.eye(4)-D)/2
print("at balance, the antiunitary fixes all four inputs and swaps sector projections")
