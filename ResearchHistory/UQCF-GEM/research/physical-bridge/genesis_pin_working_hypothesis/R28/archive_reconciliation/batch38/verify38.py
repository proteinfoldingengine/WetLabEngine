"""Second crossing check using an independent dense construction. Run in this directory.
Python 3.10+, NumPy and SymPy. Output bounds in u are numerical illustrations.
"""
if not __debug__:
    raise RuntimeError('Assertions required')
import sympy as s
import numpy as np
import json
from pathlib import Path as P

k=s.kronecker_product
W=[s.eye(2),s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
rng=np.random.default_rng(20260928)
for _ in range(47):a=rng.normal(0,.035,9);b=rng.normal(0,.055,27)
b=b.reshape(3,3,3)+np.array([[.11,-.045,0],[.025,.085,0],[0,0,.06]])
cs=[s.Rational(*float(r).as_integer_ratio()) for r in [*a,*b.flat]]
assert list(map(str,cs)) == json.loads(P('candidate46.json').read_text())['coefficients']
def op(p):return k(*[W[p.get(j,0)] for j in range(3)])
terms=[op({i:u}) for i in range(3) for u in range(1,4)]
terms+=[op({i:u,j:v}) for i,j in [(0,1),(1,2),(2,0)] for u in range(1,4) for v in range(1,4)]
rho=(s.eye(8)+sum((q*o for q,o in zip(cs,terms)),s.zeros(8)))/8
assert rho.trace()==1 and all(s.expand((rho-s.eye(8)/40)[:i,:i].det(method='domain-ge'))>0 for i in range(1,9))
U=op({0:3})-op({0:1,1:1})
z=s.Symbol('z',real=True)
post=rho+z*(U*rho*U/2-rho)
m=[s.expand((q*post).trace()) for q in terms[:18]]
C=s.Matrix(3,3,m[9:])-s.Matrix(m[:3])*s.Matrix(m[3:6]).T
f=s.Poly(s.expand(C.det()),z)
r=json.load(open('exit38.json'))['crossing']
print('degree',f.degree(),'number of real roots over [0,1/2]',f.count_roots(0,s.Rational(1,2)))
print('Root in u',[-s.log(1-2*s.Rational(v)).evalf(22)/2 for v in r['z_bounds']])
assert f.count_roots(0,s.Rational(1,2))==f.count_roots(*map(s.Rational,r['z_bounds']))==1
assert s.expand(f.as_expr()-sum(s.Rational(x)*s.binomial(4,i)*(2*z)**i*(1-2*z)**(4-i) for i,x in enumerate(r['bernstein'])))==0
assert f.eval(s.Rational(r['z_bounds'][0]))>0>f.eval(s.Rational(r['z_bounds'][1]))
print('Verified coefficient identity, exact positivity, bracket and uniqueness.')
