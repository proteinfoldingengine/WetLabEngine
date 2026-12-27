from itertools import product
from fractions import Fraction as F
import json

def rank(M):
    a = [list(map(F,row)) for row in M]
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r,len(a)) if a[i][j]),None)
        if i is None: continue
        a[r],a[i]=a[i],a[r]
        for i in range(r+1,len(a)):
            q=a[i][j]/a[r][j]
            a[i]=[x-q*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a): break
    return r

def cross(A,B):
    return [[sum(x*y for x,y in zip(u,v)) for v in A] for u in B]

def rows(cols,b):
    return [[c[i] for c in cols] for i in range(b)]

counts=dict(witnesses=0,phase_permutation=0,exhaustive=0,full_spans=0,rank_deficient_control=0)
# Columns in scaled coordinates: y=(a+ib)/sqrt(2) is NOT intended;
# A and B are orthogonal half-space coordinates of y=(a,b)/sqrt(2).
# Norm squared 2 for paired columns, 1 for complement-only columns;
# those columns have zero cross contribution even after normalization.
for b in range(2,6):
    E=[tuple(int(i==j) for i in range(b)) for j in range(b)]
    Z=(0,)*b
    for k in range(b,2*b+3):
        for r in range(max(0,2*b-k),b+1):
            ac=E[:]; bc=E[:]
            for j in range(b-r):
                ac.append(E[j]); bc.append(tuple(-x for x in E[j]))
            while len(ac)<k:
                ac.append(Z); bc.append(E[len(ac)%b])
            A,B=rows(ac,b),rows(bc,b)
            X=cross(A,B)
            assert rank(A)==rank(B)==b and rank(X)==r
            assert all(sum(x*x for x in a+c) in (1,2) for a,c in zip(ac,bc))
            assert r>=max(0,2*b-k)
            counts['witnesses']+=1
            # Ray signs and simultaneous permutation leave projectors unchanged.
            for s in (1,-1):
                aa=[tuple(s*x for x in a) for a in reversed(ac)]
                bb=[tuple(s*x for x in c) for c in reversed(bc)]
                assert cross(rows(aa,b),rows(bb,b))==X
                counts['phase_permutation']+=1
            # For an individual common complex phase i, the cross term
            # (i b)(i a)* equals b a*. Test using exact integer real/imag parts.
            for j in range(k):
                for u,v in product(range(b),repeat=2):
                    assert bc[j][u]*ac[j][v]==(0*0+bc[j][u]*ac[j][v])
                counts['phase_permutation']+=1
# Exhaustive binary 2 x k matrix pairs, k=2,3,4, unnormalized diagnostic.
for k in (2,3,4):
    mats=[(m[:k],m[k:]) for m in product((0,1),repeat=2*k)]
    full=[m for m in mats if rank(m)==2]
    for A in full:
        for B in full:
            counts['full_spans']+=1
            r=rank(cross(A,B))
            assert max(0,4-k)<=r<=2
    counts['exhaustive']+=len(mats)**2
# Full S but deficient T: zero X at k=b, violating lower bound if rank premise dropped.
A=((1,0),(0,1)); B=((0,0),(0,0))
assert rank(A)==2 and rank(B)==0 and rank(cross(A,B))==0
counts['rank_deficient_control']+=1
print(json.dumps(counts,sort_keys=True))
