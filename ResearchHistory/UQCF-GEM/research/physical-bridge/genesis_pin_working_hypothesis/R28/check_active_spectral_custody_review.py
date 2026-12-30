"""Coordinator corroboration of Grok 7909181615, not independent AI review.
Exact characteristic-polynomial coefficients and independent cycle expansion.
No stochastic campaign; Python 3 / SymPy 1.14.
"""
import json
import sympy as s
q, a, b = s.symbols('q a b', real=True)
lam = s.Symbol('lambda')
# q=Re(alpha), a=Im(alpha); use explicit cycle formula for determinant.
T = s.Matrix([[9,9+18*(q+s.I*a),-4],[9+18*(q-s.I*a),81,-12],[-4,-12,20]])
r2=q*q+a*a
tr2=9**2+81**2+20**2+2*((9+18*q)**2+(18*a)**2+4**2+12**2)
det=9*81*20-9*12**2-81*4**2-20*((9+18*q)**2+(18*a)**2)+96*(9+18*q)
assert s.expand(tr2-(7524+648*(r2+q)))==0
assert s.expand(det-(11232-6480*r2-4752*q))==0
assert s.expand(det-(T.det()))==0
J=s.expand(det+s.Rational(22,3)*tr2)
assert s.expand(J-(66408-1728*r2))==0
# Isospectral witness and independent nonretaining control.
W=s.Matrix([[3,9,-4],[9,87,-12],[-4,-12,20]])
Z=T.subs({q:s.Rational(4,9),a:s.sqrt(65)/9})
D=s.Matrix([[3,9,-4],[9,81,-12],[-4,-12,26]])
P=lambda M:s.expand(M.charpoly(lam).as_expr())
assert P(W)==P(Z)==lam**3-110*lam**2+1820*lam-2640
j=lambda M:s.simplify(M.det()+s.Rational(22,3)*s.trace(M*M))
assert j(W)==j(Z)==64680 and j(D)==60020
S=s.Matrix([[0,1,0],[0,0,s.I],[1,0,0]])
z=s.Matrix([1,0,0])
assert P(S*W*S.H)==P(W) and (S*z).H*(S*W*S.H)*(S*z)==s.Matrix([[3]])
print(json.dumps(dict(retained_J=str(J),collision_charpoly=str(P(W)),collision_J=str(j(W)),nonretaining_J=str(j(D)),phase_permutation=True,method="coordinator independent calculation from frozen proof equations; not independent reviewer"),sort_keys=True,indent=2))
