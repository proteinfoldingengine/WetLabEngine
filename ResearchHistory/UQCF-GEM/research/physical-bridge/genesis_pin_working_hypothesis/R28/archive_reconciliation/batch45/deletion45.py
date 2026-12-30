"""Exact deletion controls. Off-diagonal entries of M are y/sqrt(3)."""
from fractions import Fraction as Q
from itertools import combinations
import json

if not __debug__:
    raise SystemExit('Enable assertions')
H = Q(2, 3)
# Pointer (xx, xu/sqrt(3), uu) before normalization.
rows = {'A': (36, -4, 5), 'B': (106, -7, 54), 'C': (5, 2, 9)}
def rate(row, M):
    a, r, b = row
    h, y, t = M
    return (a*h + 2*r*y + b*t)/(a+b)
target = {k: rate(row,(H,0,0)) for k,row in rows.items()}
assert list(target.values()) == [Q(24,41), Q(53,120), Q(5,21)]
def positive(h,y,t):
    return min(h,t) >= 0 and h*t >= y*y/3
def fmt(M):
    return list(map(str,M))

def solve(i,j,t):
    a,r,b = rows[i]
    c,s,f = rows[j]
    # a*(h-H) + 2*r*y + b*t = 0 and likewise for the second retained row.
    h = H + (r*f-s*b)*t/(a*s-c*r)
    y = (c*b-a*f)*t/(2*(a*s-c*r))
    return h,y,t

# Use the same strictly sub-threshold d for all deletions. Search for a
# rational feasible witness only. No optimization or sharp subthreshold claimed.
results = {}
# A dyadic search first succeeded at 125/192. The same witnesses
# also work at the smaller, simpler 65% value, checked explicitly below.
d = Q(13,20)
for i,j in combinations(rows,2):
    omit, = set(rows)-{i,j}
    for k in range(1,40):
        h,y,t = M = solve(i,j,Q(1,2**k))
        if not positive(*M) or not positive(d-h,-y,d-t): continue
        assert [r for r in rows if rate(rows[r],M)!=target[r]] == [omit]
        # x passes for all flags. z responds via M/d only on the
        # conclusive subspace of the flag. Skips never occupy that space.
        results[omit] = dict(M=fmt(M),omitted_rate=str(rate(rows[omit],M)))
        break
assert len(results)==3 and 0<d<H
# Omit one skip. Ignore flags. On z use diag(2/3,0) on pointer L.
# On x use I or the complementary matrix, depending on the retained skip.
M = (H,0,0)
assert all(rate(rows[k],M)==target[k] for k in rows)
for name,N in [('skip_4',(1-H,0,Q(1))),('skip_1',(Q(1),0,Q(1)))]:
    r4 = rate(rows['C'],N)
    r1 = (r4+rate(rows['C'],M))/2
    assert (r4==1) == (name=='skip_1')
    assert (r1==Q(1,2)) == (name=='skip_4')
    results[name] = dict(M=fmt(M),x_block=fmt(N),skip_rates=fmt([r4,r1]))
print(json.dumps(dict(d=str(d),entries=['xx','sqrt(3)*xu','uu'],
                      omitted=results),indent=2))
