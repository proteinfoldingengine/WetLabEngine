"""Coordinator corroboration of comment 7897795087; not independent review."""
import contextlib, io
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    import record_phase_relation as r
from sympy import eye, zeros, I, Rational as Q, sqrt, kronecker_product as kron
# Use independent rank-two spectral certificates starting from frozen w.
w=r.comp(r.spec[0])*r.f
d2=s.simplify((w.H*w)[0]); assert d2==Q(49,176)
a,b=kron(w,r.f),kron(r.f,w)
C=(I*a*b.H-I*b*a.H)/2
assert r.tr(r.E*C)==0 and C.rank()==2 and r.tr(C*C)==d2**2/2
print("c=i: optimal gap 49/352; SWAP zero")
# Orthogonal unitary interface change on H; normalized w and orthogonal v.
u=w/sqrt(d2); v=next(v for j in range(1,5) if (v:=(eye(5)[:,j]-u*(u.H*eye(5)[:,j])[0]))!=zeros(5,1))
v=v/sqrt(s.simplify((v.H*v)[0]))
T=eye(5)-r.p(u)-r.p(v)+u*v.H+v*u.H
r.eq(T.H*T,eye(5));r.eq(T*r.f,r.f);r.eq(u.H*T*u,zeros(1))
a,b=kron(w,r.f),kron(r.f,T*w)
C=(a*b.H+b*a.H)/2
assert r.tr(r.E*C)==0 and r.tr(C*C)==d2**2/2
print("orthogonal interface mismatch: optimal gap 49/352; SWAP zero")
# Every local invariant effect has zero contrast: arbitrary scalar coefficient
# drops out by exact block pinching, not merely a chosen example.
assert r.independently_pinched(C)==zeros(25)
print("local phase-invariant product access: zero")
# Correlated, non-product pure states in one charge sector.
a,b=a/sqrt(d2),b/sqrt(d2)
p,m=(a+b)/sqrt(2),(a-b)/sqrt(2)
D=r.p(p)-r.p(m)
r.eq(r.common(D),D);r.eq(r.independently_pinched(D),zeros(25))
assert D.rank()==2 and r.tr(D*D)==2
print("non-product correlated charge states: common gap 1; independent phases zero")
