"""Direct denominator enumeration using the scalar criteria."""
from fractions import Fraction as F
from math import gcd

def grid(n):
    return sorted(F(a,b) for b in range(1,n+1) for a in range(b+1)
                  if gcd(a,b)==1)

print("asymmetric-memory-v1|p|t|det0|collision|bias|regime")
for p in grid(16):
    if not F(1,2)<p<1:
        continue
    q=1-p
    for t in grid(10):
        d=q*(p-q)*t
        z=q*(p-q)*(t-1)
        b=q*(2*(p-q)*t-p)
        regime=("rank2" if t==0 else "collision" if t==1 else
                "baseline" if t>=p/(2*(p-q)) else "gain")
        print(p,t,d,z,b,regime,sep="|")
