from fractions import Fraction as F
w=F(1)
weights=[F(2),F(25,7),-F(25,7)]
lo=[F(4,5),F(1,2),F(3,5)]
hi=[F(1),F(3,5),F(7,10)]
n=sum(a*b for a,b in zip(weights,lo))
s=sum(a*(b if a>0 else d) for a,b,d in zip(weights,lo,hi))
assert n==F(87,70)>F(6,5)>=s==F(31,35)
print('negative-weight endpoints',n,s)
assert F(3)>2 and F(1,2)==F(2,4)
print('saturation: endpoint gives 3w > 2w; minimizer w/2 gives w')
# independent normalized Gram check for second fixture (the full W is in author proof).
L=F(1,8)
for sign in (1,-1):
    k=-L+sign*F(1,2)
    h1=1-L/2-k; h2=1-L/2-F(3,8)*k
    assert k*k==2*L*h1 and min(h1,h2)>0
    for s,t in [(F(1),F(0)),(F(3,5),F(4,5)),(F(3,5),-F(4,5))]:
        assert s*s*h1+t*t*h2+L/2+k*s==1
    J=h1+h2+L
    assert J=={1:F(95,64),-1:F(183,64)}[sign]
    assert 0<J/48<1
    print('additional fixture sign',sign,'J/w',J,'positive remaining isometry allocation',1-J/48)
