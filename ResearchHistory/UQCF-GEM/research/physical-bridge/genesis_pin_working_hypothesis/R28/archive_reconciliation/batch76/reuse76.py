"""The recorded middle events are free. Can they lower the extra state count?"""
from check76 import C, via, patterns, rect
from itertools import permutations
for T,W in patterns:
    E=rect(W,T)&C
    missing=E-via
    chosen=next(seq for seq in permutations(W,len(T)) if set(zip(seq,T))<=missing)
    assert len(set(chosen))==len(set(T))==5
    for i,a in zip(chosen,T):
        for j,b in zip(chosen,T):
            if i!=j:
                assert (i,b) not in E or (j,a) not in E
    cols=[rect([w for w in W if (w,t) in missing],[t]) for t in T]
    assert set.union(*cols)==missing
    print('five incompatible covers',list(zip(chosen,T)))
    print('remaining column sizes',list(map(len,cols)))
