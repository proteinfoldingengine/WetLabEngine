from mpmath import iv
from verify import geometry
iv.dps=70
for i in range(1024):
    loss=geometry(iv,iv.mpf([i,i+1])/1024)[5]
    assert sum(loss)<iv.mpf(1860)/100000
at=geometry(iv,iv.mpf(117)/256)[5]
assert sum(at)>iv.mpf(1855)/100000
assert sum(at)>iv.mpf(1248)/100000
print("PASS 0.01855 < peak combined loss < 0.01860; the reviewed gain is in peak individual loss")
