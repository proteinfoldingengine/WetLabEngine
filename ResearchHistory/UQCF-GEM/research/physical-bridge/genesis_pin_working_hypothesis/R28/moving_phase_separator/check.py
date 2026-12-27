"""Diagnostic at first cell where the moving interval certificate fails."""
from moving import *
x,y=Q(139015,262144),Q(278033,524288)
m=(x+y)/2
assert not all(tests(x,y))
assert all(tests(m,m)) and direct(m)[0] and fixed.excluded(m,m)
# Same point is excluded by both moving and fixed cuts; not a feasible crossing.
print("PASS failed interval reproduced, midpoint excluded by both cuts",m)
