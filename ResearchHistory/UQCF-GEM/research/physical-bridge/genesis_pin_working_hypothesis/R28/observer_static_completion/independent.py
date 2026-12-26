from fractions import Fraction as F
from itertools import product
import hashlib
V=range(-5,6)
records=[]
for a,b,c in product(V,repeat=3):
    x,y,z=map(lambda t:F(t,5),(a,b,c))
    # Eliminate the unit central pivot; test the remaining two-by-two matrix.
    d,e=1-x*x,1-y*y
    if d>=0 and e>=0 and (z-x*y)**2<=d*e:
        records.append(f'{a},{b},{c}')
assert len(records)==635 and len(set(records))==635
canonical='\n'.join(sorted(records))+'\n'
print(f'accepted={len(records)} sha256={hashlib.sha256(canonical.encode()).hexdigest()}')
# Complex conjugate witness: middle pivot with real adjacent entries, complex residual.
a=b=F(4,5); c=F(16,25); y=F(1,5)
assert (1-a*a)*(1-b*b)-(c-a*b)**2-y*y==F(56,625)
assert 2*y/3==F(2,15)
# Endpoint exactness and zero exclusion.
for z in (F(7,25),F(1)):
    assert (z-a*b)**2==(1-a*a)*(1-b*b)
assert (F(0)-a*b)**2>(1-a*a)*(1-b*b)
print('complex witness and endpoints passed')
