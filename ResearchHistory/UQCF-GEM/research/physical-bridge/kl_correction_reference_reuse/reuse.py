"""Exhaustive classical permutation-subclass checks. Linear proof covers arbitrary unitary maps."""
from itertools import permutations
from collections import Counter
from math import factorial
if not __debug__: raise RuntimeError('enable assertions')
for d in (2,3):
    for r in range(d,3*d+1):
        # Register decomposition A=0..d-1, B=d..d+r-1.
        # First use maps A to the first d places of B.
        a=tuple(range(d))
        s=tuple(x+d for x in a)
        other=(*a,*range(2*d,d+r))
        run=Counter(); p2=Counter()
        for perm in permutations(other):
            U=s+perm
            part=tuple(U[x] for x in a)
            assert part==s
            p2[sum(U[x]>=d for x in part)]+=1
            stages=[]
            while min(part)>=d:
                assert set(part).isdisjoint({x for h in stages for x in h})
                stages.append(part)
                part=tuple(U[x] for x in part)
            run[len(stages)]+=1
            assert len(stages)*d<=r
            if len(stages)*d==r: assert max(part)<d
        assert sum(p2.values())==factorial(r)
        assert max(p2)==min(d,r-d) and max(run)==r//d
        print('d', d, 'r',r,'extensions',sum(p2.values()),'most returning at 2',max(p2),'longest full run',max(run))
