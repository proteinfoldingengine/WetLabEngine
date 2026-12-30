"""Verify the Fourier minimum in the archived multichart table.
Run in 03_multichart_search with src/pr169_verify.py at the cited PR169 blob.
"""
from hashlib import sha1,sha256
from itertools import product
from pathlib import Path
from collections import Counter
import cmath, json, mpmath as mp, runpy
if not __debug__:
    raise RuntimeError('Assertions required')
p=Path('src/pr169_verify.py')
b=p.read_bytes()
assert sha1(b'blob %d\0'%len(b)+b).hexdigest()=='49091e4fcfe67406e21c90d5ca934e50b77ed208'
shape=runpy.run_path(str(p))['SHAPE']
data=Path('multichart_search.out.json').read_bytes()
assert sha256(data).hexdigest()=='192ba4d0e3ace4dc72015a2d5be7d425e5064d650e6e6a8009c7a4912ff630ab'
arch=json.loads(data)['min_abs_shape_fourier_coefficient_over_8_orientations_121_momenta']
mp.mp.dps=85
roots=[mp.exp(2*mp.pi*mp.j*k/11) for k in range(11)]
double=[]
high=[]
for flip,sx,sy in product((0,1),(-1,1),(-1,1)):
    pts=frozenset((sx*q[flip])%11 + 11*((sy*q[1-flip])%11) for q in shape)
    assert len(pts)==25
    for m in range(121):
        vals=[(m%11)*(q%11)+(m//11)*(q//11) for q in pts]
        hist=Counter(k%11 for k in vals)
        assert sum(hist.values())==25 and len({hist[k] for k in range(11)})>1
        double.append(abs(sum(cmath.exp(2j*cmath.pi*k/11) for k in vals)))
        high.append(abs(mp.fsum(hist[k]*roots[k] for k in range(11))))
assert len(high)==968 and abs(arch-min(high))<mp.mpf('1e-12')
assert max(abs(a-b) for a,b in zip(double,high))<mp.mpf('1e-12')
print('968 sums, no uniform residue histogram')
print('stored',arch,'double',min(double),'same float',arch==min(double))
print('85-digit calculation, rounded to 40 significant digits',mp.nstr(min(high),40))
print('maximum absolute difference over 968 sums',mp.nstr(max(abs(a-b) for a,b in zip(double,high)),8))
