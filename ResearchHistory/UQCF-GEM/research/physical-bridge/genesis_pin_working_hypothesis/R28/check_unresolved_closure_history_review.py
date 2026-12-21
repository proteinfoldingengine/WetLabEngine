"""Separate coordinator exact check using three real moments, not matrix/Kraus verifier."""
from fractions import Fraction as F
import json
def step(v):
    a,r,t=v
    return a/2-r/3+t/9,r/3-2*t/9,4*t/9
def closure(v):
    a,r,t=v
    return a/4-r/3+5*t/9
def hist(v):
    w=step(v)
    return closure(v),closure(w),closure(step(w))
def recovered(v):
    a,b,c=hist(v)
    return F(162,41)*(a-5*b+6*c)
d=(F(1,2),)*3
h=(F(271**2,73802),F(-271*19,73802),F(19**2,73802))
az=(d[0]-F(32,690),d[1]-F(1,10),d[2]-F(9,230))
assert hist(d)==(F(17,72),F(181,1296),F(1961,23328))
assert hist(h)[1]==hist(d)[1] and h[2]/3==F(361,221406)
assert 1-az[0]-az[2]>0 and az[0]*az[2]-az[1]**2>0
assert hist(az)[:2]==hist(d)[:2] and az[2]/3==F(53,345)
assert hist(az)[2]==F(224039,2682720)
assert (az[0]+az[2])**2-4*(az[0]*az[2]-az[1]**2)==F(304729,690**2)
# Basis of the three real input moments proves the identity without state sampling.
for v in ((F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1))):
    assert recovered(v)==v[2]/3
# No-hit C depth after reversible silent swap; no normalization of the remainder.
swap=(F(1,2),F(0),F(0))
assert hist(swap)[1]==F(1,16) and recovered(swap)==0
assert hist((F(1),F(0),F(0)))[1]==F(1,8)
res={"d":[str(a) for a in hist(d)],"sharp_depth1":str(hist(h)[1]),"sharp_G":str(h[2]/3),
"alternative_G":str(az[2]/3),"alternative_depth2":str(hist(az)[2]),
"alternative_minor":str(az[0]*az[2]-az[1]**2),"alternative_z":str(1-az[0]-az[2]),
"silent_swap_depth1":str(hist(swap)[1]),"identity_on_three_real_moment_axes":True}
print(json.dumps(res,indent=2,sort_keys=True))
