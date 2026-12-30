"""Exact radical test with rational enclosing intervals from integer square roots."""
if not __debug__: raise RuntimeError("Enable assertions")
from fractions import Fraction as Q
from math import isqrt
class I:
    def __init__(self,x,y=None):
        self.lo = Q(x)
        self.hi = Q(x if y is None else y)
        assert self.lo <= self.hi
    def __add__(self,b):
        b=box(b)
        return I(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,b):return self+(-box(b))
    def __rsub__(self,b):return box(b)-self
    def __mul__(self,b):
        b=box(b)
        p=[u*v for u in (self.lo,self.hi) for v in (b.lo,b.hi)]
        return I(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=box(b)
        assert b.lo>0
        return self*I(1/b.hi,1/b.lo)
    def __rtruediv__(self,b):return box(b)/self
def box(x):
    return x if isinstance(x,I) else I(x)
def sqrt(x):
    m=10**30
    def floor(y):
        assert y>=0
        return isqrt((y.numerator*m*m)//y.denominator)
    x=box(x)
    return I(Q(floor(x.lo),m),Q(floor(x.hi)+1,m))
def inside(name,x,lo,hi):
    assert Q(lo)<x.lo<=x.hi<Q(hi)
    print(lo,'<',name,'<',hi)
a,b=Q(9,14),Q(5,14)
eta=1/sqrt(3)
k=Q(3,2)/eta
tau=2*eta*sqrt(a*b)
z,h=Q(2677,100000),Q(-123,1000)
s,r=sqrt(z),sqrt(a-z)
t=k*z/r
w=sqrt(b-k*k*z-t*t)
e=t+eta*r
T=tau+s*h/2
d=e*e+w*w
q=(w*T-e*sqrt(d*(1-h*h)-T*T))/d
l=(T-w*q)/e
f=2*a-41*z-22*t*t-h*h-q*q
inside('w',w,'0.410','0.411')
inside('q',q,'0.013','0.014')
inside('l',l,'0.992','0.993')
inside('Qxx',f,'0.00009351','0.00009352')
d0=w*q/tau
inside('signed ratio',1-2*d0,'0.97973096','0.97973097')
inside('relative squared Frobenius error',2*d0*d0,'0.0002054169','0.0002054170')
inside('relative Frobenius error',sqrt(2)*d0,'0.0143323','0.0143325')
