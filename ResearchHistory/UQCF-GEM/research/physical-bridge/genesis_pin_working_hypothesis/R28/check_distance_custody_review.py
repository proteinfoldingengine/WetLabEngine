"""Coordinator corroboration of reviewer extensions; not independent peer review."""
import sympy as S
R=S.Rational
ax,au,r,i,D=S.symbols('ax au r i D', real=True)
g=S.Matrix([[1+3*ax,3*(r-S.I*i)],[3*(r+S.I*i),1+3*au]])/(2*D)
disc=S.expand((g[0,0]-g[1,1])**2+4*g[0,1]*g[1,0])
assert S.simplify((disc-9*(ax+au)**2/(4*D**2)).subs(i**2,ax*au-r**2))==0
assert ((S.eye(2)+3*S.eye(2)/2)/2).eigenvals()=={R(5,4):2}
assert S.simplify(R(17,2352)/(1+2*S.sqrt(15)/35)-(R(85,11184)-17*S.sqrt(15)/39144))==0
n=S.Matrix([S.sqrt(R(2,3)),1/S.sqrt(3)])
z=S.Matrix([0,1])
orig=R(9,14)*n*n.T+R(5,14)*z*z.T
alt=R(18,43)*n*n.T+R(25,43)*z*z.T
altpost=(R(18,43)*R(5,4)*n*n.T+R(25,43)*R(1,2)*z*z.T)/R(35,43)
assert (altpost-orig).applyfunc(S.simplify)==S.zeros(2)
d2=S.simplify(S.trace((altpost-alt)**2)/2)
assert d2>0
assert orig.det()==R(15,98)
assert set(orig.eigenvals())=={(7+S.sqrt(19))/14,(7-S.sqrt(19))/14}
print("universal rank-one discriminant checked; mixed compression floor 5/4; sharp quiet lower bound verified")
print("altered B posterior equals original quiet; distance squared to altered prior =",d2)
