"""Exact identities and uniform bounds for the R27 arc from L=3136.
Run with SymPy and assertions enabled. See GAP_FLOOR.md for the proof.
"""
if not __debug__:
    raise RuntimeError("Run with assertions enabled")

import sympy as S
from sympy import I, Rational as Q

a,b,p,q,u,v,s,t,R,P,U,V = S.symbols("a b p q u v s t R P U V", real=True)
def C(z):
    return (1 + I*z)/(1 - I*z)
def equal(x,y):
    assert S.cancel(x-y)==0
def numerator(x,y,L,h,k):
    z = 64 + 3*x + 5*y
    return (z*S.conjugate(z)-L)*(1+h*h)*(1+k*k)/4

D = 177-128*s**2*t**2
E = 207+177*t**2
K = 15+320*t
J = 15-320*t
H = (-177*U + 15*V + 320*t*V**2 - 207*t**2*U*V**2
     + t**2*U**2*(320*t*V**2-15*V))
equal(numerator(C(a),-C(b),3844,a,b).subs({a:-s*t*R,b:-s*t}),
      s**2*t**2*(335-30*R-D*R**2))
equal(numerator(I*C(p),C(q),4770,p,q).subs({p:-t*P,q:-t}),
      t*(t**2*J*P**2+E*P-K))
equal(numerator(I*C(u),-C(v),3490,u,v).subs({u:t*U,v:-t*V}),t*H)
equal(C(-t*P)/C(-s*t*R),C(t*(s*R-P)/(1+s*R*P*t**2)))
equal(C(-t)/C(-s*t),C(-t*(1-s)/(1+s*t**2)))
equal(C(-s*t)/C(-t)**2,C(t*(2-s*(1-t**2))/(1-t**2+2*s*t**2)))
# The positive roots, in a form regular at t = 0.
r = 335/(15+S.sqrt(225+335*D))
p0 = 2*K/(E+S.sqrt(E**2+4*t**2*J*K))
equal(335-30*r-D*r**2,0)
equal(t**2*J*p0**2+E*p0-K,0)
equal(H.diff(U),-177-207*t**2*V**2+2*t**2*U*(320*t*V**2-15*V))
equal(H.diff(V),15+640*t*V-414*t**2*U*V+t**2*U**2*(640*t*V-15))

T,M = Q(1,40),Q(1,5)
assert 243**2 < 225+335*(177-128*M**2*T**2) < 225+335*177 < 245**2
assert Q(5,4) < Q(335,260) < Q(335,258) < Q(4,3)
assert 320*T < 15 and (15+320*T)/207 <= Q(1,9)
assert max(Q(1,9),M*Q(4,3)) < Q(1,3)
assert (M*Q(5,4)-Q(1,9))/(1+M*Q(4,3)*Q(1,9)*T**2) > Q(1,8)
assert -177+2*T**2*15/3 < 0
assert 15-414*T**2/3-15*T**2/9 > 0
assert 15-15*T**2/9 > 0
assert -Q(177,8)+15*(1-M)+320*T*(1-M)**2 < 0
w = T*(2-M)
assert 2*M < 1 and 1120*w**2/(1+w**2)>2
print("R27 floor arc verified: [3136,3138]")
