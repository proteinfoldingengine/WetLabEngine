"""Separate check of the sign corollary, after the main packet was frozen.
This uses rational rotations on the three-dimensional Pauli vectors.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from collections import Counter

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def flip(a):
    return tuple(-x for x in a)
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def half_turn(axis,v):
    return tuple(2*x*dot(axis,v)/dot(axis,axis)-y for x,y in zip(axis,v))

leaves = [tuple(Q(i==j) for i in range(3)) for j in range(3)]
hub = tuple(Q(-m,7) for m in (2,3,6))
family = leaves+[hub]
def decide(group,target):
    # Positive certificate: unequal invariant score multisets.
    s = sorted(dot(x,target) for x in group)
    t = sorted(dot(x,flip(target)) for x in group)
    if s != t:
        return True
    # Negative certificate: an explicit proper rotation of the group and target.
    axis = group[0] if len(group)==1 else add(*group)
    assert dot(axis,axis) > 0
    assert set(half_turn(axis,a) for a in group)==set(group)
    assert half_turn(axis,target)==flip(target)
    return False

for target in family:
    rem = [x for x in family if x!=target]
    cases = []
    for partition in product((0,1,2), repeat=3):
        if 1 not in partition or 2 not in partition: continue
        if partition.index(1)>partition.index(2): continue
        groups=[[a for a,k in zip(rem,partition) if k==c] for c in (1,2)]
        tests = [decide(g,target) for g in groups]
        cases.append(all(tests))
    assert len(cases)==6 and all(x==(target==hub) for x in cases)
    print("Target",family.index(target),"both groups distinguish",sum(cases),"of",len(cases))
