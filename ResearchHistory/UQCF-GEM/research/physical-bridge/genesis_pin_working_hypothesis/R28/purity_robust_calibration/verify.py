"""Exact rational checks of the purity-robust calibration bound."""
from fractions import Fraction as Q
from itertools import product
from math import prod as _product

r = Q(4, 5)
e = 1-r
p = r*r+e*e
assert p == Q(17,25) and (2*r-1)**2 == 2*p-1

def density(d, proxy, tail):
    return [r*(i==proxy)+e*(i==tail) for i in range(d)]

def mismatch(rows):
    return sum(abs(a+b-c-d) for a,b,c,d in zip(*rows))/2

def case(d, proxies, tails):
    return mismatch([density(d,a,b) for a,b in zip(proxies,tails)])

assert case(5,(0,1,0,2),(3,3,4,4)) == r+2*e == Q(6,5)
assert case(4,(0,1,0,1),(2,2,3,3)) == 2*e == Q(2,5)
assert case(4,(0,1,0,1),(2,3,2,3)) == 0
assert case(2,(0,0,1,1),(1,1,0,0)) == 2*(2*r-1) == Q(6,5)

def bounds(z, w, lo, hi):
    return max(lo,(z-(1-w)*hi)/w),min(hi,(z-(1-w)*lo)/w)

rows=[density(5,a,b) for a,b in zip((0,1,0,2),(3,3,4,4))]
proxies=(0,1,0,2)
checked=0
for m in (2,3,4):
    for labels in product(range(4),repeat=m):
        # For diagonal independent states the real cycle is an all-equal draw.
        z=sum(_product(rows[k][i] for k in labels) for i in range(5))
        target=int(len({proxies[k] for k in labels})==1)
        lo,hi=bounds(z,r**m,0 if m==2 else -1,1)
        assert lo<=target<=hi
        checked+=1
z=sum(_product(rows[k][i] for k,i in enumerate(indices))
      for indices in product(range(5),repeat=4) if len(set(indices))==4)
lo,hi=bounds(z,r**4,0,1)
assert lo<=0<=hi
print("Sharp mixed upper 6/5; matched residuals 0 versus 2/5; qubit restricted 6/5")
print("Exact product cycle intervals checked:",checked)
print("Scaled product antisymmetric interval contains the pure-proxy determinant")

# A noncommuting proxy family verifies the signed invariant identities.
from sympy import Matrix, Rational as S
from itertools import combinations
vectors = [Matrix([1,0,0]),Matrix([S(3,5),S(4,5),0]),Matrix([0,1,0]),Matrix([0,0,1])]
P = [v*v.T for v in vectors]
H = P[0]+P[1]-P[2]-P[3]
sgn = (1,1,-1,-1)
F = {(i,j):(P[i]*P[j]).trace() for i,j in combinations(range(4),2)}
s = 2+F[0,1]+F[2,3]-sum(F[i,j] for i in (0,1) for j in (2,3))
k = 2*(F[0,1]-F[2,3])+2*sum(sgn[i]*sgn[j]*sgn[l]*(P[i]*P[j]*P[l]).trace()
                              for i,j,l in combinations(range(4),3))
assert s == (H**2).trace()/2 and k == (H**3).trace()/3 and k != 0
print("Signed pair and triple formulas match the direct operator moments")
