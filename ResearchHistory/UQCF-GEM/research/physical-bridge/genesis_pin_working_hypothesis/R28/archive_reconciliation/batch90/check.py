"""Exact integer replay. Squared amplitudes use rational arithmetic."""
from itertools import combinations, product
from fractions import Fraction as F
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
basis=[(1,0,0),(0,1,0),(0,0,1)]
pairs=list(combinations(basis,2))+[((1,1,1),(1,-2,1))]
# Each row below is (primary basis index, auxiliary basis index, amplitude).
# Irrational coefficients represented by squared weights and disjoint supports.
paths=[[(0,0,F(1))],[(1,0,F(1,2)),(2,1,F(1,2))],[(3,1,F(1))]]
assert len({p for col in paths for p,b,w in col})==4
assert all(sum(w for p,b,w in col)==1 for col in paths)
def cross(x,y,b,c):
    # Inner product of primary vectors conditioned on auxiliary b,c.
    return sum(a*d*w for a,d,col in zip(x,y,paths) for p,j,w in col if j==b==c)
for x,y in pairs:
    assert dot(x,y)==0
    assert all(cross(x,y,b,c)==0 for b,c in product(range(2),repeat=2))
def prob(x):
    return cross(x,x,1,1)/dot(x,x)
assert list(map(prob,basis))==[0,F(1,2),1]
assert prob(pairs[-1][0])==prob(pairs[-1][1])==F(1,2)
# Diagonal mixtures half in the middle and half at opposite ends.
assert abs((prob(basis[2])-prob(basis[0]))/2)==F(1,2)
# All projection candidates are diagonal because all basis pairs are tested.
def feasible(m):
    return all(dot([u*t for u,t in zip(x,m)],y)==0 for x,y in pairs)
assert [m for m in product((0,1),repeat=3) if feasible(m)]==[(0,0,0),(1,1,1)]
assert feasible((0,F(1,2),1))
# Negative control, moving the middle probability breaks the fourth pair.
assert not feasible((0,F(1,3),1))
print("4 pairs preserved, 16 cross terms zero, auxiliary endpoint distance 1")
print("mixed endpoint distance 1/2, nontrivial projections 0, rejecting control passed")
