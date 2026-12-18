"""Exact feedback check for the balanced generator, including the original trajectory."""
from feedback import Z,x,y,p,a0,t,I,diag,u,v,w,comm,check,sqrt
from local import G as W
from sympy import trace,Rational as R, factor
def f(m): return -I*comm(p,m)
def g(m): return I*comm(a0,m)
def l(m): return f(m)+g(m)
def tr(m): return factor(trace(m)/3)
D=Z*W
origin=(x*x.H-y*y.H)*W
X=diag(u*Z[0,0],v*Z[1,1]/3,w*Z[2,2]/5)
def phase(m): return tr(origin*m)
def pop(m): return 3*tr(a0*m)
r=sqrt(1-v)
sn,cs=2*t/(1+t*t),(1-t*t)/(1+t*t)
A=pop(D)
check("population",A,5*sn*cs/(432*r))
check("phase rate",phase(g(D)),-R(5,54)*A)
check("phase acceleration",phase(g(l(D))),-R(25,23328)*(cs**2-sn**2))
check("feedback curvature",pop(f(g(D))),-R(23,12)*A)
check("total curvature",pop(l(l(D))),-R(23,6)*A)
check("correlation route",phase(g(D-X)),phase(g(D)))
check("equal curvature",pop(f(g(D-X))),pop(f(g(D))))
h=sqrt(138)*t/(1+t*t)**2
for m,expected in [(X,-25*h*(1423*t*t+1265)/111064608),
                   (D,-25*h*(t*t-1)/34992)]:
    check("changing term returned",phase(l(g(l(m)))),expected)
    check("derivative of changing term",phase(g(l(l(m)))),expected)
    check("local return",pop(l(l(g(l(m))))),R(207,10)*expected)
check("all mixed third local",phase(l(l(l(X)))-f(f(f(X)))),
      -5*h*(7469*t*t+6739)/55532304)
check("all mixed third actual",phase(l(l(l(D)))-f(f(f(D)))),
      -5*h*(49*t*t-1)/100602)
print("PASS: phase return, population curvature, correlation and cancellation checks")
