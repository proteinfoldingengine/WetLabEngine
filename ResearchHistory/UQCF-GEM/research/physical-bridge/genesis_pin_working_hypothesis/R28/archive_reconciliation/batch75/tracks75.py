"""Run python3 tracks75.py from the Batch 75 directory without -O."""
from math import gcd
from check75 import C, P, I, events, H, A, B, check

# Detect any other vertex on the same supporting line.
for i,(x,y) in enumerate(P):
    seen=set()
    for j,(u,v) in enumerate(P):
        if i==j:
            continue
        a,b=x-u,y-v
        g=gcd(a,b)*(1 if a>0 or (a==0 and b>0) else -1)
        direction=a//g,b//g
        assert direction not in seen
        seen.add(direction)
out=[set() for i in I]
for i,j in C:
    dt=events[j][0]-events[i][0]
    assert dt>0 and sum((a-b)**2 for a,b in zip(P[i],P[j]))<4*dt*dt
    out[i].add(j)
# Any concatenated directed track sequence has duration t_end - t_start.
reach=[s.copy() for s in out]
for i in reversed(I):
    for j in out[i]:
        assert j>i
        reach[i].update(reach[j])
assert reach==out
print('No collinear triple, all 34825 tracks below speed 2, no new pairs under composition')


# Two controls from the independent review.
assert min(H)>0
def blocked(S):
    return sum(H[i]+H[j]>2*(events[j][0]-events[i][0]) for i,j in C if i in S and j in S)
assert [blocked(S) for S in (A,B,set(I))]==[16,15,14726]
third=check([279,273,260,256,229],[192,149,99,111,180,139,189,166,161,198])
assert third.isdisjoint({286,266})
print('14726 pairs fail the height bound. Pattern III survives deleting 286 and 266.')

