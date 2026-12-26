"""Separate coordinator corroboration of spectral access order; no imported author checker."""
from fractions import Fraction as F
from itertools import product
import json

# Principal minors and characteristic coefficients from explicit entries.
def moments(a,b):
    # a,b are real, imaginary parts; all constants exact.
    z=9+18*a
    w=18*b
    p2=9**2+81**2+20**2+2*(z*z+w*w+4**2+12**2)
    det=9*81*20-9*12**2-81*4**2-20*(z*z+w*w)+2*z*4*12
    p3=3*det+F(3*110,2)*p2-F(110**3,2)
    pred=F(2143,1296)-F(7865,1296)*p2/110**2+F(3025,648)*p3/110**3
    expected=(1-a*a-b*b)/55
    assert pred==expected
    return p2,det,pred

cases={}
for n,a,b in [('idle',F(1),F(0)),('flip',F(-1),F(0)),('active',F(0),F(0)),('complex_active',F(0),F(3,5)),('pure_imag_silent',F(0),F(1)),('real_partial',F(1,2),F(0))]:
    t,d,p=moments(a,b);cases[n]=[str(t),str(d),str(p)]
assert cases['flip'][0]==cases['active'][0] and cases['flip'][2]!=cases['active'][2]
# LDL pivots via Schur complements rather than eigenvalues.
piv1=F(9);piv2=81-F((-9)**2,9)
res=-12-F((-9)*(-4),9)
piv3=20-F((-4)**2,9)-res*res/piv2
assert all(v>0 for v in (piv1,piv2,piv3))
assert piv1*piv2*piv3==9504
# Permutation trace counted as fixed basis words, not matrix eigenvectors.
words=list(product(range(3),repeat=3))
def fixed(pi): return sum(all(w[i]==w[pi[i]] for i in range(3)) for w in words)
trS=fixed((1,0,2));trC=fixed((1,2,0))
rs=F(27+3*trS+2*trC,6);ra=F(27-3*trS+2*trC,6);rm=27-rs-ra
es=F(2143-7865+6050,1296);ea=F(2143+7865+6050,1296);em=F(2143,1296)-F(6050,2592)
assert (rs,ra,rm)==(10,1,16) and (es,ea,em)==(F(41,162),F(8029,648),F(-49,72))
assert es*rs+ea*ra+em*rm==F(2143*27-7865*trS+6050*trC,1296)
print(json.dumps({'cases':cases,'LDL_pivots':list(map(str,(piv1,piv2,piv3))),
 'transposition_trace':trS,'cycle_trace':trC,'sector_ranks':list(map(str,(rs,ra,rm))),
 'sector_eigenvalues':list(map(str,(es,ea,em)))},sort_keys=True,indent=2))
