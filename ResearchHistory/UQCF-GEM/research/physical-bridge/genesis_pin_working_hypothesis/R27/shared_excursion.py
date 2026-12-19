"""Exact sign and coalescence checks for the shared-population threshold."""
import sympy as s
from sympy import I, Rational as Q, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

pmax = (67+sqrt(4105))/2
assert 65 < pmax < 66
p = s.symbols('p', real=True)
q = 67-p
def eq(a,b):
    assert s.simplify(a-b)==0
# The first two coordinates contribute Z and 64+3i-Z, of moduli p and q.
T = 64+3*I
def sign(z):
    return s.simplify(s.im(s.conjugate(T)*z))
def norm(z):
    return s.expand(z*s.conjugate(z))
d = (4105+p*p-q*q)/2
h2 = 4105*p*p-d*d
eq(h2,384*(p*q-96))
eq(h2.subs(p,pmax),0)
eq((T*(d-I*sqrt(h2))).subs(p,64)/4105,64)
h=s.symbols('h',real=True)
for eps in (1,-1):
    z=T*(d+I*eps*h)/4105
    eq(sign(z),eps*h)
    eq(norm(z).subs(h**2,h2),p*p)
    eq(norm(T-z).subs(h**2,h2),q*q)
# Non-split full-Gram singleton cases. Only x can be confined to row S.
assert sign(p)==-3*p
real_part=Q(131,2)-Q(9,262)
assert sign(real_part+3*I)<0
# Limit of J when sin(d)=0. Take cos(g)>0. Its w eigenvalue
# cannot coincide with a vt eigenvalue, for either sign of C=cos(d).
N = 4096**2+527**2
G,H = 4096/sqrt(N),527/sqrt(N)
assert 64*H-3*G>0
for C in (1,-1):
    a=C*(64*G+3*H)/sqrt(384)
    e=sqrt(384)*C*H/3
    assert s.simplify(e*e+2*a*e-1)>0
    assert s.simplify(C*a)>0
drift=(pmax-64)/72
assert Q(2132134,10**8)<drift<Q(2132135,10**8)
print("Shared population threshold",drift,"approximately",float(drift))
