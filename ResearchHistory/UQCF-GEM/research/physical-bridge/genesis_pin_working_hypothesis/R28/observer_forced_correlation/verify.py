from itertools import permutations
from fractions import Fraction as F
n_masks=n_shifts=n_nonzero=n_phase=n_product=0
for d in range(2,7):
    m=d*(d-1)
    uniform=[F(1,d*d)]*(d*d)
    product=[F(int(j!=0),m) for i in range(d) for j in range(d)]
    assert sum(product)==1 and sum(x>0 for x in product)==m
    assert [sum(product[i*d:(i+1)*d]) for i in range(d)]==[F(1,d)]*d
    assert [sum(product[j::d]) for j in range(d)]!=[F(1,d)]*d
    n_product+=1
    for p in permutations(range(d)):
        rho=[F(int(j!=p[i]),m) for i in range(d) for j in range(d)]
        assert sum(rho)==1 and sum(x>0 for x in rho)==m
        assert [sum(rho[i*d:(i+1)*d]) for i in range(d)]==[F(1,d)]*d
        assert [sum(rho[j::d]) for j in range(d)]==[F(1,d)]*d
        D=lambda a,b:sum(abs(x-y) for x,y in zip(a,b))/2
        assert D(rho,uniform)==F(1,d)
        n_masks+=1
        # Diagonal sign conjugation is an exact nonidentity commuting control.
        signs=[(-1)**i for i in range(d) for j in range(d)]
        assert [signs[k]**2*x for k,x in enumerate(rho)]==rho
        n_phase+=1
        accum=[F(0)]*(d*d)
        for s in range(d):
            out=[rho[((i-s)%d)*d+j] for i in range(d) for j in range(d)]
            assert D(rho,out)==(F(0) if s==0 else F(1,d-1))
            assert sorted(out)==sorted(rho)
            accum=[x+y/d for x,y in zip(accum,out)]
            n_shifts+=1
            n_nonzero+=s!=0
        assert accum==uniform
print(f'masks={n_masks}; shifts={n_shifts}; nonzero shifts={n_nonzero}; phase controls={n_phase}; product controls={n_product}; failures=0')
