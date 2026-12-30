"""Rational interval enclosure for the silent witness. Arithmetic adapted from ../silence_discrepancy/upper.py."""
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
    m=10**60
    def floor(y):
        assert y>=0
        return isqrt((y.numerator*m*m)//y.denominator)
    x=box(x)
    return I(Q(floor(x.lo),m),Q(floor(x.hi)+1,m))
def inside(name,x,lo,hi):
    assert Q(lo)<x.lo<=x.hi<Q(hi)
    print(lo,'<',name,'<',hi)
a,b=Q(9,14),Q(5,14)
tau=sqrt(Q(15,49))
rt=sqrt(3)
def witness(z,h,v):
    x,y=sqrt(a-z),sqrt(z)
    j=3*z/(2*x)
    w=sqrt(b/3-9*z/4-j*j)
    O=sqrt(1+v*v)
    T=tau+(y/2-v*(x+j))*h
    E=(x+3*j+7*y*v/2)/(rt*O)
    W=rt*w
    D=W*W+E*E
    p=sqrt(D*(1-O*O*h*h)-T*T)
    Qh=(W*T-E*p)/D
    Lh=(E*T+W*p)/D
    l,q=Lh/(rt*O),Qh/rt
    c,d=v*h,-v*l
    K12=(x+j)*c-7*y*d/2+3*w*q
    K21=-y*h/2+(x+3*j)*l
    F=2*a-41*z-66*j*j-h*h-3*d*d-3*q*q
    for val in [x,y,j,w,v,p,l,q,E,T,W*Lh-E*Qh,K12]:
        assert val.lo>0
    assert h.hi<0 and c.hi<0 and d.hi<0
    for eq in [K12+K21-tau,h*h+c*c+3*(d*d+q*q+l*l)-1,h*d+c*l]:
        assert eq.lo<=0<=eq.hi
    # Partial derivative in z, at fixed h,v. See FULL.md.
    X=-1/(2*x)
    J=3/(2*x)+j/(2*x*x)
    Wp=rt*(-Q(9,4)-2*j*J)/(2*w)
    Tp=(1/(4*y)-v*(X+J))*h
    Ep=(X+3*J+7*v/(4*y))/(rt*O)
    Qp=(Tp-Ep*Lh-Wp*Qh)/(W-E*Qh/Lh)
    Fp=-41-132*j*J-2*Qh*Qp/(O*O)
    assert Fp.hi < -40
    return F,K12
# This open neighborhood contains the isolated joint root and the witness.
F0,K0=witness(I('.02677','.02678'),I('-.12322','-.12320'),I('.00574','.00576'))
assert F0.lo<0<F0.hi
print("Radical branch and partial F/partial z < -40 certified over full box.")
F,K12=witness(I("0.026771585230204"),I("-0.123212149625631"),I("0.005748243824637"))
inside('F',F,'1.44e-14','1.45e-14')
inside('K12',K12,'.00558708067736','.00558708067737')
inside('relative discrepancy',sqrt(2)*K12/tau,'.0142807938820961','.0142807938820962')
inside('antisymmetric contrast ratio',1-2*K12/tau,'.97980390761048','.97980390761049')
