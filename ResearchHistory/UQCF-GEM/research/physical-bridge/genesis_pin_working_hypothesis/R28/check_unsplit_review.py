"""Exact check on the two added controls in Grok's [261] review 7973489499.
Place next to check_unsplit.py and run with Python + SymPy and assertions on.
"""
from check_unsplit import (Mat, Id, I, Q, s, tr, dy, triplet, mid, mean)

if not __debug__:
    raise RuntimeError('Enable assertions')
B = Mat([[4,1-I,2-I],[1+I,2,I],[2+I,-I,2]])/6
assert B == B.H and sorted(B.eigenvals()) == [0,Q(1,3),1]
mix = (99*B+Id)/100
for name, block, spectrum, mass, b2, exact_gap in (
        ('3 bad+',3*B,[0,1,3],1,Q(6,11),Q(8227,435600)-9*s.sqrt(11)/484),
        ('mix',mix,[Q(1,100),Q(17,50),1],Q(17,50),Q(867,13750),
         Q(33447109,13068000000)-Q(879,440000)*s.sqrt(11)),
        ('interior',Q(99,100)*mix,[Q(99,10000),Q(1683,5000),Q(99,100)],Q(1683,5000),
         Q(772497,12500000),Q(100341327,40000000000)-Q(783189,400000000)*s.sqrt(11))):
    assert block == block.H and sorted(block.eigenvals()) == spectrum
    assert tr(block*dy*block*dy)/2 == b2
    states = triplet+[mid+dy/2]
    assert all(tr(block*x)==mass for x in states)
    P = [tr(block*x*block*x) for x in states]
    gap = mean(P[:3])-P[3]
    assert gap == exact_gap and max(P[:3]) < P[3]
    if name == '3 bad+':
        assert b2 > Q(1,3) and gap < 0 < b2/4-Q(1,12)
    else:
        assert b2 < Q(1,3) and b2/4-Q(1,12) < gap < 0
    print(name, 'spectrum',spectrum,'mass',mass,'b2',b2,'mean gap',gap)
