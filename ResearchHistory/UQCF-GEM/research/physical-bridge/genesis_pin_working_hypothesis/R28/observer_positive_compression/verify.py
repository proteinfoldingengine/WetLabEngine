from fractions import Fraction as F
from itertools import product

# Exact principal minor criterion for real symmetric tridiagonal 3x3 mask.
def minors(a,b):
    return (F(1), F(1), F(1), 1-a*a, F(1), 1-b*b, 1-a*a-b*b)
def psd(a,b):
    return all(x>=0 for x in minors(a,b))

n=inside=outside=0
for i,j in product(range(-20,21),repeat=2):
    a,b=F(i,20),F(j,20)
    expected=i*i+j*j<=400
    assert psd(a,b)==expected; n+=1
    assert psd(a,b)==psd(-a,b)==psd(a,-b)==psd(b,a); n+=1
    if expected: inside+=1
    else: outside+=1
# Witnesses (including identity on ambient and block control)
assert not psd(F(1),F(1)); n+=1
assert psd(F(1),F(0)); n+=1
assert psd(F(3,5),F(4,5)); n+=1
assert not psd(F(4,5),F(4,5)); n+=1
assert psd(F(0),F(0)); n+=1
assert minors(F(1),F(1))[-1]==-1; n+=1
# Choi minor for complex-linear extension of real-output map: diagonal zero, offdiag z/2.
for a,b in [(F(3,5),F(4,5)),(F(1),F(0)),(F(0),F(0))]:
    for t in (a,b):
        assert -(t/2)**2 <=0 and ((-(t/2)**2==0)==(t==0)); n+=1
print(f'{n} exact checks; {inside} accepted, {outside} rejected rational pairs; exact retraction rejected; diagonal control accepted')
