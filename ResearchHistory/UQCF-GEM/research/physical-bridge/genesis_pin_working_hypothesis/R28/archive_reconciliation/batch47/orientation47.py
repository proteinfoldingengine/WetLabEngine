"""Exact Haar integration and stock input check for the orientation test.

Run with Python 3.12 and SymPy, no checkout needed. Use assertions enabled.
"""
from fractions import Fraction as F
from itertools import product
import json
from math import factorial

from sympy import Matrix, Rational as R, diag, eye, kronecker_product as kron
from sympy import simplify, sqrt, zeros

if not __debug__:
    raise SystemExit('Enable assertions')

# Matrix-unit token coordinates: the exchange swaps ((u,x),z) with ((z,x),u).
Z, X, U = range(3)
units = list(product(range(3), repeat=2))
first, second = ((U, X), Z), ((Z, X), U)
swap = {first:second, second:first}
assert all(swap.get(swap.get(v,v),swap.get(v,v))==v
           for v in product(units,range(3)))


def token(i, j, aligned):
    """Off-diagonal token entry up to 2/sqrt(3), as q_r conjugate(q_s)."""
    assert i != j
    return (i,j) if aligned else (j,i)


def haar(left, right):
    """Normalized Haar average of a monomial in q and its conjugate."""
    if sorted(left) != sorted(right):
        return F(0)
    return F(2 * factorial(left.count(0)) * factorial(left.count(1))
               * factorial(left.count(2)), factorial(len(left)+2))


# Form each block after the permutation and trace the token. Include both
# constant and projector parts of the weak operator at each end of S_kl.
# Polynomial index d is the power of b in a^(2-d) b^d.
def coefficient(i, j, k, l):
    result = [F(0)] * 3
    for t in units:
        v, r = swap.get((t,i), (t,i))
        w, s = swap.get((t,j), (t,j))
        if v == w:
            # A token population has the same value under conjugation.
            continue
        for p, q in product((0,1), repeat=2):
            if (not p and r != k) or (not q and l != s):
                continue
            for aligned, sign in ((True,1),(False,-1)):
                vi, vj = token(*v, aligned)
                wi, wj = token(*w, aligned)
                left = (vi,wj) + (r,)*p + (l,)*q
                right = (vj,wi) + (k,)*p + (s,)*q
                result[p+q] += F(4*sign,3) * haar(left,right)
    return result


mapping = {(Z,X,Z,X):1, (X,U,X,U):1, (Z,U,Z,U):2, (Z,U,U,Z):-2}
mapping.update({(j,i,l,k):v for (i,j,k,l),v in mapping.items()})
for indices in product(range(3), repeat=4):
    d = mapping.get(indices,0)
    assert coefficient(*indices) == [F(0), F(d,45), F(d,135)]

# Reconstruct the original two surviving modes, the in-plane weak update
# and the two pooled miss calls. Carrier and pointer basis are both z,x,u.
def outer(v):
    return v*v.H


def act(op, rho):
    return op*rho*op.H


def rotate(v,w):
    h = w*v.H - v*w.H
    return (eye(3)+h+h*h/(1+(v.H*w)[0])).applyfunc(simplify)


z, x, u = eye(3).columnspace()
n1, n2, d = (z+x)/sqrt(2), (z+x+u)/sqrt(3), (x+u)/sqrt(2)
p, p1, p2 = (eye(3)-outer(v) for v in (z,n1,n2))
H = p2*p1*p
legs = [eye(3)-p,(eye(3)-p1)*p,(eye(3)-p2)*p1*p,(eye(3)-p)*H,p*H]
T = diag(eye(3),rotate(d,x),rotate(d,x))
V = diag(rotate(n1,z),rotate(n2,z),eye(3))
cal = (T*V).applyfunc(simplify)
ops = [kron(eye(3),k)*cal for k in legs]
assert (sum((op.H*op for op in ops),zeros(9))-eye(9)).applyfunc(simplify)==zeros(9)
for op in ops:
    for e in (z,x,u):
        sector = kron(outer(e),eye(3))
        assert op*sector == sector*op

cov = Matrix([[9,-2*sqrt(3)],[-2*sqrt(3),5]])/14
raw = act(Matrix.hstack(kron(x,n2),kron(u,z)), cov)
rho = act(kron((eye(3)+outer(d))/sqrt(2),eye(3)),raw)
S = rho/rho.trace()
for _ in range(2):
    S = sum((act(ops[i],S) for i in (0,1,3,4)),zeros(9)).applyfunc(simplify)
assert S[:3,:] == zeros(3,9) and S[:,:3] == zeros(9,3)
mass = simplify(S.trace())
cross = simplify(S[3:6,6:9].trace())
omega = simplify(S[4,8]-S[5,7])
assert mass == R(1037,1044) and cross == -R(11,348)+sqrt(3)/522
assert omega == sqrt(3)/1044
# Independence before the resolved event preserves both marginals.
pointer = Matrix(3,3,lambda i,j:S[3*i:3*i+3,3*j:3*j+3].trace()).applyfunc(simplify)
carrier = sum((S[3*i:3*i+3,3*i:3*i+3] for i in range(3)),zeros(3)).applyfunc(simplify)
product_state = kron(pointer,carrier)/mass
assert (sum((product_state[3*i:3*i+3,3*i:3*i+3] for i in range(3)),zeros(3))-carrier).applyfunc(simplify)==zeros(3)
assert Matrix(3,3,lambda i,j:product_state[3*i:3*i+3,3*j:3*j+3].trace()).applyfunc(simplify)==pointer
assert simplify(product_state[4,8]-product_state[5,7])==0
assert simplify(product_state[3:6,6:9].trace())==cross
h = simplify(R(2,135)*cross)
assert h == -R(11,23490)+sqrt(3)/35235 and h < 0
print(json.dumps(dict(
    arithmetic='exact rational Haar moments and symbolic stock matrices',
    input_output_block_pairs=81, coefficients_per_pair=3,
    factor='b*(3*a+b)/135', factor_at_half='2/135',
    survival=str(mass), pointer_xu=str(cross), carrier_skew=str(omega),
    product_both_marginals_preserved=True, product_carrier_skew='0',
    h=str(h), weak_bin_tv_per_input=str(simplify(-h/4)),
    weak_bin_tv_given_survival=str(simplify(-h/(4*mass))),
    weak_bin_tv_given_survival_decimal=float(-h/(4*mass))
),indent=2))
