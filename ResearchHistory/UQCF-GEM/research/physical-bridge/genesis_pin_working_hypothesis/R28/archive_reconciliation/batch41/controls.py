"""Reconstruct the two independent review controls with exact arithmetic."""
from sympy import Matrix, Rational as Q, diag, sqrt
from centers41 import tv
from fractions import Fraction

x = Matrix([sqrt(Q(2,3)),0,0,0,1/sqrt(6),0,0,0,1/sqrt(6)])
y = Matrix([0,1/sqrt(2),0,0,0,1/sqrt(2),0,0,0])
assert x.dot(x) == y.dot(y) == 1 and x.dot(y) == 0
def restrict(v):
    matrix = v.reshape(3,3)
    return matrix * matrix.T
a, b = restrict(x), restrict(y)
assert (a**2).trace() == (b**2).trace() == Q(1,2)
assert (a+b)/2 == diag(7,4,1)/12
assert a-b == diag(1,-2,1)/6
assert sum(map(abs,(a-b).diagonal()))/2 == Q(1,3)
p,q = [list(map(lambda i:Fraction(i,4),row)) for row in [(2,1,1,0),(0,0,2,2)]]
group = lambda r: [sum(r[:2]),sum(r[2:])]
assert tv(p,q) == tv(group(p),group(q)) == Fraction(3,4)
print("Equal qutrit purities with TV 1/3. Strict refinement with TV 3/4 before and after.")
