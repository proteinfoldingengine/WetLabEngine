"""GC03B symbolic derivative and floating boundary controls. Python 3, SymPy."""
from math import asin, pi, sin, cos, gcd
from itertools import product
import sympy as S
if not __debug__:
    raise RuntimeError("enable assertions")

x,y,t=S.symbols("x y t",real=True)
D=1-t*t-x*x-y*y-2*t*x*y
u=(t+x*y)/(S.sqrt(1-x*x)*S.sqrt(1-y*y))
assert S.simplify(1-u*u-D/((1-x*x)*(1-y*y)))==0
assert S.simplify(S.diff(u,x)*S.sqrt(1-x*x)*S.sqrt(1-y*y)-(y+t*x)/(1-x*x))==0
f1=(y+t*x)/((1-x*x)*S.sqrt(D))
N=(t+t*x*x+2*x*y)*D+(y+t*x)*(x+t*y)*(1-x*x)
assert S.simplify(S.diff(f1,x)*(1-x*x)**2*D**S.Rational(3,2)-N)==0
assert S.expand((y+t*x)*(x+t*y)-x*y*(1-t)**2-t*(x+y)**2)==0
assert S.Rational(16,81)-S.Rational(4,27)>0
print("Derivative and curvature identities PASS")
for n in (5,7,9,11,13,15,101):
    def correction(t):
        a,b=asin(t/(1-t)),asin(t/(1+t))
        return n*a if n%4==3 else (n-1)*a+b
    lo,hi=0.,1/3
    for _ in range(60):
        mid=(lo+hi)/2
        if correction(mid)<pi/2:
            lo=mid
        else:
            hi=mid
    t=hi
    assert correction(t-1e-8)<pi/2<correction(t+1e-8)
    a,b=asin(t/(1-t)),asin(t/(1+t))
    if n<=15:
        penalties=[sum(s[i]==s[i-1] for i in range(n)) for s in product([-1,1],repeat=n)]
        assert min(penalties)==1 and max(penalties)==n
    if n%4==3:
        assert abs(t-sin(pi/(2*n))/(1+sin(pi/(2*n))))<1e-14
        heights=[t]*n
        step=pi/2+a
        target=-t
    else:
        heights=[t*(-1)**i for i in range(n)]
        step=pi/2-a
        target=t
    for i in range(n):
        j=(i+1)%n
        dot=heights[i]*heights[j]+(1-t*t)*cos((j-i)*step)
        assert abs(dot-target)<1e-12
        assert all(abs(sin((i-k)*step/2))>1e-9 for k in range(i))
    print(n, "fidelity distance %.10f"%(t/2))
print("PASS")
