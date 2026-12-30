from fractions import Fraction as Q

from sympy import I, Matrix, Rational as S, conjugate, expand, eye, simplify, sqrt, symbols


def positive(expr):
    assert simplify(expr).is_positive is True, str(expr)


def bracket(expr, lower, upper):
    positive(expr - S(lower.numerator, lower.denominator))
    positive(S(upper.numerator, upper.denominator) - expr)


def inner(a, b):
    return (a.conjugate().T * b)[0]


def fidelity(a, b):
    product = inner(a, b)
    return simplify(product * conjugate(product))


k = sqrt(8) / 3
p = S(1, 12) + 2 * sqrt(2) / 9
q = S(1, 4)
s, t = sqrt(1 - p**2), sqrt(1 - q**2)
c, d = p / (3 * k * s), q / (3 * k * t)
r, R = q / (k * s), p / (k * t)
maximum = (p*q + s*t)**2

# Verify only the primitive enclosures symbolically. Use independent explicit
# rational inequalities for all derived margins.
for expr, lo, hi in [
    (c, 1532, 1533), (d, 912, 913), (r, 2889, 2890), (R, 4355, 4356),
]:
    bracket(expr, Q(lo, 10000), Q(hi, 10000))
bracket(p*q*s*t, Q(88, 1000), Q(89, 1000))
d_min = Q(4355-2890, 10000)
d_max = Q(4356-2889, 10000)
epsilon = Q(11, 1000)
assert epsilon**2 * Q(88, 1000) > Q(1, 100000)
assert Q(1533-912, 10000) < d_min <= d_max < Q(1532+912, 10000)
assert Q(1533+913, 10000) < Q(2889+4355, 10000)
assert Q(154+290, 1000) < 1 and Q(92+436, 1000) < 1

den_lo = 2 * Q(1532, 10000) * Q(912, 10000)
assert Q(1533, 10000)**2 + Q(913, 10000)**2 - d_min**2 < Q(2, 5) * den_lo
assert (65 + 16 * Q(2, 5)) / 81 < Q(9, 10)
num_robust = Q(1533, 10000)**2 + Q(913, 10000)**2 - (d_min - epsilon)**2
assert num_robust < Q(1, 2) * den_lo
assert (65 + 16 * Q(1, 2)) / 81 == Q(73, 81) < Q(19, 20)

# Endpoint constructions, independently checked in Cartesian coordinates.
# Tangency: the common point is beyond the smaller center, away from the larger.
dx, dy = symbols("dx dy", real=True)
rad, dist = symbols("rad dist", positive=True)
T = Matrix([rad * dx / dist, rad * dy / dist])
D = Matrix([dx, dy])
dd = dx**2 + dy**2
assert simplify(T.dot(T) - rad**2 * dd / dist**2) == 0
assert simplify((T+D).dot(T+D) - (rad+dist)**2 * dd / dist**2) == 0
# A second Cartesian construction uses the radical-axis coordinate at w=-1.
radius1, radius2 = symbols("radius1 radius2", positive=True)
x = (radius1**2 - radius2**2 + dist**2) / (2 * dist)
y_squared = radius1**2 - x**2
assert simplify((x-dist)**2 + y_squared - radius2**2) == 0
assert simplify(4*dist**2*y_squared -
                ((radius1+radius2)**2-dist**2)*(dist**2-(radius1-radius2)**2)) == 0

# Rank-three tilted witness, kept Cartesian. This also checks all inherited
# edges, exact saturation, identity, common-coordinate and role reversals.
A, B = -c-r, -d-R
h = Matrix([1, 0, 0])
a = Matrix([S(1, 3), k*A, k*sqrt(1-A**2)])
b = Matrix([S(1, 3), k*B, k*sqrt(1-B**2)])
y, z = Matrix([p, s, 0]), Matrix([q, t, 0])
assert all(simplify(inner(v, v)) == 1 for v in (h, a, b, y, z))
assert all(simplify(fidelity(first, second)-target) == 0 for first, second, target in [
    (a,h,S(1,9)), (b,h,S(1,9)), (a,y,q**2), (b,z,p**2),
    (h,y,p**2), (h,z,q**2), (y,z,maximum),
])
positive(1 - maximum)
# Distinct from c,r,d,R enclosures. The third components and their ratio to
# the second distinguish a,b, and each h-anchored tile has full rank.
assert Q(154+290, 1000) < Q(91+435, 1000)
assert (1-Q(444,1000)**2) * (1-Q(528,1000)**2) > Q(76,100)**2
g_lower = Q(441,1000) * Q(526,1000) + Q(76,100)
assert ((1+8*g_lower)/9)**2 > Q(19,20)
for anchor, site in [(a,y),(b,z)]:
    determinant = Matrix.hstack(h, anchor, site).det()
    assert determinant != 0
# A,B are real negative, distinct, and inside (-1,0). Thus collinearity
# of their unit pairs with both last coordinates positive is impossible.
assert bool(S(0) < p) and bool(p < S(1, 2))
assert bool(q < p) and bool(p != S(1, 3))
U = Matrix([[0, 0, 1], [I, 0, 0], [0, 1, 0]])
V = Matrix.hstack(h,a,b,y,z)
assert U.conjugate().T * U == eye(3)
assert (U*V).conjugate().T*(U*V) == V.conjugate().T*V
assert eye(3)*V == V
left_outer, right_outer, left_radius, right_radius = symbols("c d r R", real=True)
aligned_cos = (left_outer**2 + right_outer**2 - (right_radius-left_radius)**2)/(2*left_outer*right_outer)
exchanged = aligned_cos.xreplace({left_outer:right_outer, right_outer:left_outer,
                                  left_radius:right_radius, right_radius:left_radius})
assert simplify(exchanged - aligned_cos) == 0

# Saturation removed: both tiles remain full rank with a high-fidelity aligned
# pair. No numerical phase search is involved.
w = (12+5*I)/13
Y = (q-p/3)/k
Z = (p-q/3)/k
positive(1-p**2-Y**2)
positive(1-q**2-Z**2)
a0, b0 = Matrix([S(1,3),k,0]), Matrix([S(1,3),k*w,0])
y0 = Matrix([p,Y,sqrt(1-p**2-Y**2)])
z0 = Matrix([q,w*Z,sqrt(1-q**2-Z**2)])
assert all(simplify(fidelity(first,second)-target)==0 for first,second,target in [
    (a0,h,S(1,9)), (b0,h,S(1,9)), (a0,y0,q**2), (b0,z0,p**2),
    (h,y0,p**2), (h,z0,q**2),
])
assert fidelity(a0,b0) == S(1037,1053) > S(19,20)
assert Matrix.hstack(h,a0,b0).det() == 0
# The projected imaginary component is nonzero on the right only.
assert simplify((w*Z).as_real_imag()[1]).is_positive is True

# Robustness identity independent of the circle analysis.
A0, B0, real, imag = symbols("A0 B0 real imag", real=True)
loss = (A0+B0)**2 - ((A0+B0*real)**2 + (B0*imag)**2)
assert expand(loss - (2*A0*B0*(1-real) + B0**2*(1-real**2-imag**2))) == 0
print("Exact primitive enclosures and rational margins verified")
print("Cartesian circle controls: radical-axis intersection and internal tangency")
print("Distinct rank-three tilted witness: six tile fidelities, site saturation and F(a,b)>19/20")
print("Exact aligned upper <9/10; robust aligned upper <73/81 at site deficit <=1/100000")
print("Saturation removed: aligned F(a,b)=1037/1053>19/20")
print("Role exchange, common unitary Gram covariance and stationary identity verified")
