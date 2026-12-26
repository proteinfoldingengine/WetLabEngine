"""Coordinator corroboration of specific Grok review controls (not a second independent review).
Exact SymPy; synthetic dimensions 3 and 5, deterministic; no parameter search.
"""
import sympy as s
from itertools import product, combinations, permutations
from math import prod

Q=s.Rational
I=s.I
double_transpositions=((1,0,3,2),(2,3,0,1),(3,2,1,0))
def sector(d):
    return [b for b in product(range(d),repeat=4) if sum(x!=0 for x in b)==2]
def act(b,p): return tuple(b[i] for i in p)
def active(b): return tuple(x!=0 for x in b)
def complement(B): return tuple(not b for b in B)
def Tmat(d):
    bs=sector(d); idx={b:i for i,b in enumerate(bs)}
    M=s.zeros(len(bs))
    for i,b in enumerate(bs):
        for p in double_transpositions:
            c=act(b,p)
            if active(c)==complement(active(b)): M[idx[c],i]+=Q(1,2)
    return bs,M
def symmetric_delta(us,bs):
    # balanced cross element, coefficient 1/24 for each of the six orientations.
    def v(b):
        return prod(us[i][k] if k else 1 for i,k in enumerate(b))
    return s.Matrix(len(bs),len(bs),lambda i,j:
        v(bs[i])*s.conjugate(v(bs[j]))/24 if active(bs[j])==complement(active(bs[i])) else 0)
bs,T=Tmat(3)
assert T==T.H
assert T.eigenvals()=={-1:9,0:6,1:9}
assert len(bs)==24
for p in permutations(range(4)):
    P=s.zeros(len(bs))
    for j,b in enumerate(bs): P[bs.index(act(b,p)),j]=1
    assert P*T==T*P
E=(s.eye(24)+T)/2
assert E.eigenvals()=={0:9,Q(1,2):6,1:9}
z=(0,1,0); y=(0,0,1); u=(0,1/s.sqrt(2),I/s.sqrt(2))
for us, expected in [((u,)*4,Q(1,8)),((z,z,y,y),Q(1,24)),((u,u,u,tuple(-x for x in u)),-Q(1,8))]:
    D=symmetric_delta(us,bs)
    assert s.simplify(s.trace(E*D))==expected
    assert D.eigenvals()=={-Q(1,24):3,Q(1,24):3,0:18}
print("dim=3 each: 81D total, 24D charge-two; T spectrum -1(9),0(6),1(9); all 24 permutation checks")
print("common complex, two pairs of different directions, sign flip: fixed effect +1/8,+1/24,-1/8; optimum remains 1/8")
# d=5 disjoint vectors: calculate only the six supported ordered basis vectors;
# for each permitted permutation there is zero overlap with complementary vector.
vs=tuple(range(1,5))
for S in combinations(range(4),2):
    b=tuple(v if i in S else 0 for i,v in enumerate(vs))
    c=tuple(v if i not in S else 0 for i,v in enumerate(vs))
    assert all(act(b,p)!=c for p in double_transpositions)
print("dim=5 each: four orthogonal active directions; fixed effect zero, balanced optimum 1/8")
# Haar marginal maps: integer unimodularity, independent of root enumeration.
A=s.Matrix([[1,0,0],[0,1,0],[0,0,1],[1,1,-1]])
ds=[A[list(k),:].det() for k in combinations(range(4),3)]
assert all(abs(d)==1 for d in ds)
print("triple Haar marginal integer determinants:",ds)
# Charge-2 counterexample outside class: independent sign, common a.
assert sum((k for k in (1,-1)))/2==0
assert sum(k*k for k in (1,-1))/2==1
print("charge-2 premise removal: first relative moment zero; second relative moment one")
# 3-record noninvariant counterexample: exact character support, no phase-origin preferred.
from itertools import product
roots=(1,I,-1,-I)
law=[(a,b,a*b) for a,b in product(roots,repeat=2)]
assert all(s.simplify(sum(a[i]*s.conjugate(a[j]) for a in law))==0 for i,j in combinations(range(3),2))
assert s.simplify(sum(a*b*s.conjugate(c) for a,b,c in law)/16)==1
print("three-record no-common-charge control: all pair first moments zero; unbalanced third moment one")
