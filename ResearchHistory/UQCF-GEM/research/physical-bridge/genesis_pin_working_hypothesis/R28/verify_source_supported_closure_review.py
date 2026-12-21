"""Coordinator corroboration of two universal coverage notes in Grok exact-version review 7902823562; no RNG."""
import sympy as s
a,b,c=s.symbols("a b c",real=True)
R=s.Rational
z,x,u=[s.eye(3)[:,i] for i in range(3)]
n=(z+x+u)/s.sqrt(3)
N=n.row_join(z)
Ex=(1+3*a)/2; Eu=(1+3*b)/2
A=s.Matrix([[9*Ex/14,-s.sqrt(12)*c/14],[-s.sqrt(12)*c/14,5*Eu/14]])
# Imaginary effect off-diagonal drops out of both real projector traces.
r=N*A*N.T
D=s.simplify(s.trace(r))
Q=s.eye(3)-z*z.T; P1=s.eye(3)-(z+x)*(z+x).T/2
t=s.simplify(s.trace(Q*r)/D); y=s.simplify(s.trace(P1*r)/D)
assert s.simplify(R(7,3)*D*t-Ex)==0
assert s.simplify(R(14,5)*D*(2*y-t)-Eu)==0
assert s.solve([s.trace(Q*r)-R(3,7)*D,s.trace(P1*r)-R(11,28)*D],(b,c))=={b:a,c:0}
J=R(17,336)*a*(1-2*a)/((1+3*a)/2)
assert s.simplify(s.diff(J,a)+17*(6*a*a+4*a-1)/(168*(3*a+1)**2))==0
critical=(s.sqrt(10)-2)/6
assert s.simplify(J.subs(a,critical)-(R(17,216)-17*s.sqrt(10)/756))==0
print("PASS: universal density inverse, complete equal-reading equations, derivative and sharp maximum")
