"""CPSS exact verifier: finite segment/point calibrations, mathematical comparisons only."""
import sympy as s
from itertools import product
I=s.I
R=s.Rational
def eq(x,y):
    return s.simplify(s.expand_complex(x-y))==0
def rho(v):
    return v*v.H
def real(z):
    return s.simplify(s.re(z))
r,e,f=[s.eye(3)[:,j] for j in range(3)]
count=0
for a,b,h,ends,k in product(
    [R(3,5),R(5,13)],
    [0], # b is computed from a
    [f,3*I*e/5+4*f/5],
    [(1,1),(1,-1),(I,-I),(1,I)],
    [0, R(1,2), I/2, -I/2, (3+4*I)/5, -1]):
    b=s.sqrt(1-a*a)
    hb,hz=b*e,b*h
    d=hb-hz
    v=s.simplify(hb-d*(d.H*hb)[0]/(d.H*d)[0])
    n=s.sqrt(s.simplify((v.H*v)[0]))
    assert eq((d.H*v)[0],0) and n!=0
    z0,z1=map(s.sympify,ends)
    dz=z1-z0
    t=0 if dz==0 else max(0,min(1,real((k-z0)*s.conjugate(dz))/s.simplify(dz*s.conjugate(dz))))
    c=s.simplify(z0+t*dz)
    dist=s.sqrt(s.simplify((k-c)*s.conjugate(k-c)))
    def M(hh,kk):
        return rho(a*r)+rho(hh)+kk*a*r*hh.H+s.conjugate(kk)*a*hh*r.H
    for hh in [hb,hz]:
        assert all(eq(x,0) for x in M(hh,c)-((1-t)*M(hh,z0)+t*M(hh,z1)))
    if dist==0:
        E=s.zeros(3)
    else:
        u=s.simplify((k-c)/dist)
        E=rho((r+s.conjugate(u)*v/n)/s.sqrt(2))
        assert all(eq(x,0) for x in E*E-E)
    def p(hh,kk):
        return real(s.trace(E*M(hh,kk)))
    for kk in [z0,z1,k,0,1,I,-1,-I]:
        assert eq(p(hb,kk),p(hz,kk))
    gap=s.simplify(p(hb,k)-max(p(hb,z0),p(hb,z1)))
    assert eq(gap,a*n*dist)
    assert all(eq(s.trace(rho(r)*M(hb,kk)),a*a) for kk in [k,z0,z1])
    count+=1
print("exact segment/point cases:",count)
print("two targets, density convexity, neutrality, sharp gap, sector-blind controls: PASS")
