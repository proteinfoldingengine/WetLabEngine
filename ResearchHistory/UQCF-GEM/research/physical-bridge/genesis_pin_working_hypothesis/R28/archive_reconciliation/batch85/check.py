from fractions import Fraction as F
from itertools import product
# Complement counterexample in o,p,u,v order
cols = list(zip('oppv', [1,0,1,1]))
assert len(set(cols)) == 4
for z in [(1,1,2,1),(1,1,1,2)]:
    print('owner, record zero', F(z[1]+z[2],5), F(z[1],5))
for k in range(101):
    d=F(k,100)
    for p,q,e in [((1+d)/2,(1-d)/2,(1-d)/2),(d,0,(1-d)/(2-d))]:
        assert p-q==d
        assert (1-p)*(1-e)==e if q==0 else 1-p==q==e
        for i,j in product(range(11), repeat=2):
            a,b=[F(i,10)*(1-t)+F(j,10)*t for t in (p,q)]
            assert a-b<=d and max(1-a,b)>=e
print('202 endpoint models, 24442 grid tests passed')
