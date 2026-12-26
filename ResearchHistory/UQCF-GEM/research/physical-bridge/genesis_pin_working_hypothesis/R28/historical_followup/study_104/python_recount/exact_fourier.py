"""Exact Fourier minimum for the PR169 incidence shapes. Standard library only.
Run in archived 03_multichart_search with src/pr169_verify.py from INPUTS.md.
"""
import ast
from collections import Counter, defaultdict
from fractions import Fraction as Q
from hashlib import sha1
from itertools import product
from pathlib import Path
if not __debug__:
    raise RuntimeError('Run with assertions enabled')
b=Path('src/pr169_verify.py').read_bytes()
assert sha1(b'blob %d\0'%len(b)+b).hexdigest()=='49091e4fcfe67406e21c90d5ca934e50b77ed208'
shape,=[ast.literal_eval(n.value) for n in ast.parse(b).body if isinstance(n,ast.Assign)
        and any(isinstance(t,ast.Name) and t.id=='SHAPE' for t in n.targets)]
assert len(set(shape))==len(shape)==25

# P_j(x) = z^j + z^-j, where x = z + z^-1. Coefficients ascend.
P=[[2,0,0,0,0,0],[0,1,0,0,0,0]]
for j in range(2,6):
    P.append([a-b for a,b in zip([0]+P[-1][:-1],P[-2])])
F=[int(k==0)+sum(P[j][k] for j in range(1,6)) for k in range(6)]
assert F==[1,3,-3,-4,1,1]
def at(c,x):
    v=0
    for a in reversed(c):
        v=v*x+a
    return v

# Five disjoint sign changes exhaust the degree. The largest root is
# 2 cos(2 pi/11) since cos decreases on [0,pi].
ends=[-2,Q(-3,2),-1,0,1,2]
assert all(at(F,a)*at(F,b)<0 for a,b in zip(ends,ends[1:]))
lo,hi=Q(1),Q(2)
for _ in range(210):
    m=(lo+hi)/2
    if at(F,m)<0: lo=m
    else: hi=m
assert at(F,lo)<0<at(F,hi)
def bounds(c):
    return (sum(a*(lo if a>=0 else hi)**j for j,a in enumerate(c)),
            sum(a*(hi if a>=0 else lo)**j for j,a in enumerate(c)))
sets=defaultdict(list)
for flip,sx,sy in product((0,1),(-1,1),(-1,1)):
    for p,q in product(range(11),repeat=2):
        counts=Counter((sx*p*xy[flip]+sy*q*xy[1-flip])%11 for xy in shape)
        corr=[sum(counts[j]*counts[(j-t)%11] for j in range(11)) for t in range(11)]
        assert sum(corr)==625 and corr[1:]==corr[:0:-1]
        # |sum z^j|^2 = corr[0] + sum corr[t]*P_t(x). Remove P_5
        # by P_5(x) = -1 - sum_{j=1}^4 P_j(x).
        c=[corr[0]-corr[5],0,0,0,0]
        for t in range(1,5):
            for k in range(5): c[k]+=(corr[t]-corr[5])*P[t][k]
        sets[tuple(c)].append((flip,sx,sy,p,q))
assert sum(map(len,sets.values()))==968
ranked=sorted((bounds(c),c) for c in sets)
assert all(a[0][1]<b[0][0] for a,b in zip(ranked,ranked[1:]))
(l,h),winner=ranked[0]
assert l>0
scale=10**40
from math import isqrt
low=isqrt(l.numerator*scale**2//l.denominator)
assert Q(low,scale)**2<l<=h<Q(low+1,scale)**2
print('968 coefficients;',len(sets),'distinct squared magnitudes with disjoint rational bounds')
print('minimum squared polynomial, ascending coefficients:',winner)
print('multiplicity:',len(sets[winner]))
print('first minimizer (flip,sx,sy,p,q):',sets[winner][0])
print('strict lower bound on magnitude:',Q(low,scale))
print('strict upper bound on magnitude:',Q(low+1,scale))
print('minimum magnitude between 0.%040d and 0.%040d'%(low,low+1))
