"""Revision 24, Python 3.10+. Exact finite controls with no outside data or packages.
Run python check.py. Assertions must be on. This checks consequences of specified
maps and coefficients. It does not reconstruct the writer or derive a contact.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial
if not __debug__:
    raise RuntimeError("Run without -O")

def parity(n):
    space=list(product(range(2), repeat=n))
    arms=[[x for x in space if sum(x)%2==k] for k in range(2)]+[space]
    for k in range(n):
        for subset in combinations(range(n),k):
            for sample in arms:
                assert len({tuple(x[j] for j in subset) for x in sample})==2**k
                for v in product(range(2),repeat=k):
                    assert sum(tuple(x[j] for j in subset)==v for x in sample)*2**k==len(sample)
    def rates(p):
        return tuple(F(sum(p[x]!=x for x in sample),len(sample)) for sample in arms)
    flip={x:tuple(1-j for j in x) if len(set(x))==1 else x for x in space}
    assert all(flip[flip[x]]==x for x in space)
    assert rates(flip)==((F(1,4),)*3 if n==3 else (F(1,4),0,F(1,8)))
    print(n,"bits, change rates even/odd/uniform",*rates(flip))
    if n==3:
        # Adjacent transpositions generate all site permutations.
        swaps=[{x:x[:k]+(x[k+1],x[k])+x[k+2:] for x in space} for k in range(2)]
        good=[]
        for images in permutations(space):
            p=dict(zip(space,images))
            if all(p[s[x]]==s[p[x]] for s in swaps for x in space):
                good.append(rates(p))
        assert sorted(good)==[(v,)*3 for v in (0,F(1,4),F(3,4),1)]
        print("Site-equivariant bijections among 40320:",len(good))
parity(3)
parity(4)
# At g=h=1 the sign contrast follows from exact powers of the 2x2 block.
# a,b are the first column of H**j. The factor (-i)**j is applied below.
def moments(h):
    a,b=1,0
    for j in range(5):
        yield a/F(factorial(j))
        a,b=F(a-b,2),F(b-a,2)+h*b
m=[x-y for x,y in zip(moments(1),moments(-1))]
assert m==[0,0,0,F(1,12),F(1,24)]
assert -F(2,165)*m[4]==-F(1,1980)
print("Occupied amplitude contrast at unit strengths through order 4: i*s^3/12 + s^4/24")
print("Tag 3 quartic coefficient:",-F(2,165)*m[4])
# Quiet decoder. Assume the slot coefficients in the cited derivation.
# A(x)=a+bx, S(x)=c+dx. Minimize A(x)^2/S(x) on [0,1].
a=F(49,72); b=F(11,9)-a; c=F(151,324); d=F(124,81)-c
def rate(x):return (c+d*x)/(F(1,2)+F(3,2)*x)
def fidelity(x):return (a+b*x)**2/(c+d*x)
assert d-3*c<0 and (rate(1),rate(0))==(F(62,81),F(151,162))
x=(a*d-2*b*c)/(b*d)
assert b*d>0 and x==F(1709,4485) and 0<x<1
assert fidelity(x)==F(11934,13225)>F(2,3)
assert fidelity(x)<min(fidelity(0),fidelity(1))
assert c+d/3==F(133,162)
print("Ray-conditioned success interval:",rate(1),rate(0))
print("Worst squared fidelity:",fidelity(x),"at x =",x)
print("Mean success:",c+d/3)
print("PASS")
