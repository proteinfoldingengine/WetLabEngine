from itertools import product,accumulate
from fractions import Fraction as F
assert __debug__
for r in range(1,9):
    m=2**r
    w=[2**i for i in range(r)]+[m+1]
    a={}
    for signs in product([-1,1],repeat=r+1):
        p=[0]+list(accumulate(x*y for x,y in zip(signs,w)))
        assert len(set(p))==len(p) and p[-1]%2==0
        a[signs]=p[-1]//2
    expected={tuple(1 if mask>>i&1 else -1 for i in range(r+1)):
              (mask if mask<m else mask+1)-m for mask in range(2*m)}
    assert a==expected
    grid=set(range(-m,m+1))-{0}
    assert set(a.values())==grid and set(a.values())!=grid|{0}
    S=[{j+z for z in grid} for j in range(m+1)]
    assert not set.intersection(*S)
    for j in range(m+1):
        assert all(j in S[i] for i in range(m+1) if i!=j)
    h=F(1,10*m)
    b=(m+1)*h/2
    g=1+(m-1)*h/2
    assert 0<g-b<1<g+b<3
    print(m+1,len(a),'passed')

