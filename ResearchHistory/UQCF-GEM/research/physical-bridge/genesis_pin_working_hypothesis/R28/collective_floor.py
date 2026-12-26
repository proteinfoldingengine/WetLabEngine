"""Rigorous rational interval certificate for the archived six-copy floor.
Python 3.10+, standard library, assertions enabled. No numerical optimizer.
"""
from fractions import Fraction as Q
from math import isqrt
if not __debug__:
    raise RuntimeError("Enable assertions")
S=10**42
class I:
    def __init__(self,x,y=None):
        self.l=Q(x)
        self.h=self.l if y is None else Q(y)
        assert self.l<=self.h
    def __add__(self,o):
        o=iv(o)
        return I(self.l+o.l,self.h+o.h)
    __radd__=__add__
    def __neg__(self):
        return I(-self.h,-self.l)
    def __sub__(self,o): return self+-iv(o)
    def __rsub__(self,o): return iv(o)+-self
    def __mul__(self,o):
        o=iv(o)
        m=[x*y for x in (self.l,self.h) for y in (o.l,o.h)]
        return I(min(m),max(m))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=iv(o)
        assert o.l>0
        return self*I(1/o.h,1/o.l)
    def __rtruediv__(self,o): return iv(o)/self
def iv(x): return x if isinstance(x,I) else I(x)
def root(x):
    x=iv(x)
    assert x.l>0
    return I(Q(isqrt(int(x.l*S*S)),S),Q(isqrt(int(x.h*S*S))+1,S))
def bounds(x,digits):
    p=10**digits
    return (x.l*p).__floor__(),(x.h*p).__ceil__()
F=I(1)/4
u=root(Q(242,265))
v=root(Q(23,265))
a=I(59)/69
b=16*root(5)/69
r=root(101-20*a)
A=(10-a)/r
B=b/r
c=1/(20*r)
def check(G,sign):
    G=iv(G)
    x=I(sign)/400
    l=-sign*a/(200*b)
    h=(1-u)*l/v
    k=v/(2*u)
    y=k*(G-F)
    D=F*G-y*y
    assert D.l>0
    V=G*(1-x*x/D)
    M=(G*l*l+2*y*l*h+F*h*h)/D
    Z=x*(G*l+y*h)/D
    T=1-F-G
    assert V.l>0 and (T-M).l>0
    z=Z+root(V*(T-M))
    t3=(z-Z)/V
    t1=(G*(l-x*t3)+y*h)/D
    t2=(y*(l-x*t3)+F*h)/D
    assert t3.l>0
    mu=A*B/(2*t3)-B*B/4
    assert mu.l>0
    zp=(t2*t2+t3*t3-2*k*t1*t2-1)/(2*t3)
    slope=A*A-B*B/4-A*B*zp
    score=(F-c+A*A*G-A*B*z+B*B*T/4)/2
    if G.h>G.l and G.h-G.l<Q("1e-18"):
        # Equality fixes G through h, then z. The other orientation has negative z.
        assert (t2-k*t1).l>0 or (t2-k*t1).h<0
        assert z.l>Q("0.063") and (v*(t2*x+t3*y)+u*z).h<Q("-0.057")
    return slope,score
for sign in (1,-1):
    L,R=Q(59334,10**7),Q(59335,10**7)
    check(I(L,R),sign)
    assert check(L,sign)[0].h<0<check(R,sign)[0].l
    for _ in range(48):
        mid=(L+R)/2
        slope=check(mid,sign)[0]
        if slope.h<0: L=mid
        else:
            assert slope.l>0
            R=mid
    result=check(I(L,R),sign)[1]
    assert 0 < R-L < Q("1e-18")
    print("Equality fixes G and excludes opposite orientation PASS")
    print("Orientation sign",sign)
    print("G bracket, units 1e-18",bounds(I(L,R),18))
    print("Floor bracket, units 1e-18",bounds(result,18))
    assert result.l>Q('0.12373923271762') and result.h<Q('0.12373923271763')
print("Positive Gram block, positive multiplier, opposite slope signs PASS")
