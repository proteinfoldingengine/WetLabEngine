"""Rational controls on all 272 pairs of the 33-site cut. Standard library only."""
from fractions import Fraction as F
from itertools import product

weights = [i*i for i in range(1, 34)]
p = [F(w, sum(weights)) for w in weights]
left, right = p[:16], p[16:]
a, b = sum(left), sum(right)
assert (a, b, a+b) == (F(8,67), F(59,67), 1)
independent = (b*a, b*b, a*a, a*b)
assert sum(independent) == 1
cases = [0, a*b/2, a*b, (a*b+a)/2, a]
for delta in cases:
    # In order 00,01,10,11. Evaluate the diagonal states without matrix algebra.
    w = (delta, b-delta, a-delta, delta)
    assert sum(w) == 1 and min(w) >= 0
    mean = sum(q*n for q,n in zip(w, [0,1,1,2]))
    v = sum(q*(n-mean)**2 for q,n in zip(w, [0,1,1,2]))
    assert mean == 1 and v == 2*delta
    assert sum(abs(l-r) for l,r in zip(w, independent))/2 == abs(v-2*a*b)
    assert (w == independent) == (v == 2*a*b)
    signs = [0,0,0]
    for u,t in product(left,right):
        joint = [F(0)]*4
        for branch,prob in enumerate(w):
            l = u/a if branch & 2 else 0
            r = t/b if branch & 1 else 0
            for h,event in enumerate(((1-l)*(1-r), (1-l)*r, l*(1-r), l*r)):
                joint[h] += prob*event
        assert sum(joint) == 1 and joint[2]+joint[3]==u and joint[1]+joint[3]==t
        cov = joint[3]-u*t
        assert cov == u*t*(v/(2*a*b)-1)
        assert (cov == 0) == (v == 2*a*b)
        signs[1 + (cov>0) - (cov<0)] += 1
    assert sum(signs)==272 and max(signs)==272
    print(f"variance {v} counts negative/zero/positive {signs}")
print("PASS")
