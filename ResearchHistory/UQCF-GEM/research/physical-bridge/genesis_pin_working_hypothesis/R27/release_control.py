"""Exact path between spectral sectors after releasing one local scalar."""
if not __debug__:
    raise RuntimeError("Run with assertions enabled")

import sympy as s
from sympy import I, Rational, Matrix, sqrt
A = Matrix([8,sqrt(3),sqrt(5)])
B = Matrix([8,sqrt(3),-sqrt(5)])
X = Matrix([8,I*sqrt(3),sqrt(5)])
Y = Matrix([8,I*sqrt(3),-sqrt(5)])
t = s.symbols('t',real=True)
def equal(a,b):
    assert s.cancel(a-b)==0
def norm(z):
    return s.cancel(z*s.conjugate(z))
v = Matrix([8,sqrt(3),0])
p = v*(64+3*I)/67 + Matrix([0,0,-sqrt(5)])
u = (1+I*t)/(1-I*t)
Z = p + u*(Y-p)
end = Rational(67,61)
equal((Z.H*Z)[0],72)
equal((A.H*Z)[0],59+3*I)
equal((B.H*Z)[0],69+3*I)
equal(Z[2],-sqrt(5))
equal(norm(Z[0])-64,768*t*(67-61*t)/(67**2*(1+t**2)))
equal((X.H*Z)[0],(3770+384*u)/67)
L = norm((X.H*Z)[0])
equal(L.subs(t,0),3844)
equal(L.subs(t,end),Rational(2576852,821))
for i,w in enumerate([64,3,5]):
    equal(norm(Z[i]).subs(t,end),w)
S = sum((a*a.H for a in (A,B,X,Z)),s.zeros(3))
equal((S.subs(t,0)-20*s.eye(3)).det(),0)
assert s.simplify((100*S.subs(t,end)-2090*s.eye(3)).det())<0
print("One scalar released. All five complex overlaps fixed. L from 3844 to 2576852/821.")
