"""Exact checks for the resolved-branch ambiguity. Python 3 and SymPy, no data files."""
import json
from sympy import I, Matrix, Rational as r, diag, eye, kronecker_product as kron
from sympy import simplify, sqrt, symbols, zeros

checks = 0


def equal(left, right):
    global checks
    delta = left - right
    if hasattr(delta, "applyfunc"):
        ok = delta.applyfunc(simplify) == zeros(*delta.shape)
    else:
        ok = simplify(delta) == 0
    if not ok:
        raise AssertionError((left, right))
    checks += 1


def proj(v):
    return v * v.H


def act(a, rho):
    return a * rho * a.H


def prob(p, rho):
    return simplify((p * rho).trace())


def turn(a, b):
    # The archived canonical rotation in the real plane of two unit rays,
    # here with positive overlap. Its action off the plane is the identity.
    c = (a.H * b)[0]
    k = b * a.H - a * b.H
    return (eye(3) + k + k * k / (1 + c)).applyfunc(simplify)


def lift(k):
    return kron(eye(3), k)


z, x, u = eye(3).columnspace()
n1, n2, d = (z + x) / sqrt(2), (z + x + u) / sqrt(3), (x + u) / sqrt(2)
p, p1, p2 = [eye(3) - proj(v) for v in (z, n1, n2)]
h = p2 * p1 * p
k0 = eye(3) - p
legs = [k0, (eye(3) - p1) * p, (eye(3) - p2) * p1 * p, k0 * h, p * h]
B = [lift(k) for k in legs]
G, Q = lift(p), lift(k0)
V = diag(turn(n1, z), turn(n2, z), eye(3))
U = (diag(eye(3), turn(d, x), turn(d, x)) * V).applyfunc(simplify)
equal(U.H * U, eye(9))
equal(sum((b.H * b for b in B), zeros(9)), eye(9))
for e, n in zip((z, x, u), (n1, n2, z)):
    equal(U * kron(e, n), kron(e, z))
equal(U.H * G * U, diag(p1, p2, p))
equal(V.H * G * V, U.H * G * U)
equal(B[2].H * B[2], lift(proj(u)) / 3)
equal(legs[4][1:, 1:], Matrix([[r(1, 2), -r(1, 3)], [0, r(2, 3)]]))
equal(legs[4][1:, 1:].det(), r(1, 3))
# On G the last branch admits this explicit left inverse.
back = lift(diag(0, legs[4][1:, 1:].inv()))
equal(back * B[4], G)
equal(B[0] + back * B[4], eye(9))
alpha, beta = symbols("alpha beta", complex=True)
L = (alpha * Q + beta * G) * U
for j, b in enumerate(B):
    equal(b * L, (alpha if j == 0 else beta) * b * U)
    equal(b * lift(h), b * B[3 if j == 0 else 4])
equal(L, alpha * B[0] * U + beta * back * B[4] * U)
# Disk realization in a Kraus basis with alpha=(1,0).
a, b = symbols("a b", real=True)
gamma = a + I*b
T = Q + gamma.conjugate() * G
residual = 1 - a**2 - b**2  # nonnegative on the closed disk
equal(T.H * T + residual * G, eye(9))
for leg in B:
    equal(leg * T, leg if leg == B[0] else gamma.conjugate() * leg)
    equal(leg * G, zeros(9) if leg == B[0] else leg)

# Original paired input. The unnormalized covariance of the two surviving
# loss labels is the lower block of the rank-two row-space projector.
rows = Matrix([[1 / sqrt(2), 0], [0, 1 / sqrt(3)], [-r(1, 2), -r(1, 3)]])
gram = rows * (rows.H * rows).inv() * rows.H
cov = gram[1:, 1:] / gram[1:, 1:].trace()
equal(cov, Matrix([[9, -sqrt(12)], [-sqrt(12), 5]]) / 14)
basis = Matrix.hstack(kron(x, n2), kron(u, z))
raw = act(basis, cov)


def after_weak(q):
    weak = kron((eye(3) + proj(q)) / sqrt(2), eye(3))
    state = act(weak, raw)
    return state / state.trace()


perp = after_weak((z + u) / sqrt(2))
tag3 = act(B[3] * U, perp).applyfunc(simplify)
ket = kron(z, z)
weight = r(5, 688)
equal(tag3, weight * proj(ket))
equal((B[0] * U * basis)[:, 0], kron(x, z))
quiet_x = act(B[0] * U, after_weak(x))
equal(quiet_x.trace(), 1)
for route, expected in ((V, r(4, 41)), (U, 0)):
    equal(prob(G, act(route, quiet_x)), r(24, 41))
    equal(act(B[2] * route, quiet_x).trace(), expected)

# Competing corrections are applied only after the given first failure.
left, right = U * ket, (Q - G) * U * ket
equal(left, kron(z, (z - x) / sqrt(2)))
equal(right, kron(z, (z + x) / sqrt(2)))
equal((left.H * right)[0], 0)
for j, leg in enumerate(B):
    equal(proj(leg * left), proj(leg * right))
    equal(leg * right, (1 if j == 0 else -1) * leg * left)
writer = Matrix.vstack(*B)
equal(writer.H * writer, eye(9))
equal(((writer * left).H * (writer * right))[0], 0)
# Project only the fresh coherent five-label record, leaving both qutrits alone.
read03 = (B[0] + B[3]) / sqrt(2)
rho = (proj(T * left) + residual * proj(G * left)).applyfunc(simplify)
equal(rho.trace(), 1)
equal(prob(G, rho), r(1, 2))
equal(prob(lift(p1), rho), (1 + a) / 2)
equal(prob(G, act(U, rho)), (1 + a) / 2)
equal(act(read03, rho).trace(), (5 + 4*a) / 16)
pooled = act(Q, rho) + act(G, rho)
equal(prob(G, act(U, pooled)), r(1, 2))
for leg in B:
    equal(act(leg, rho), proj(leg * left))
for vec, before, coherent in ((left, 1, r(9, 16)), (right, 0, r(1, 16))):
    equal(prob(lift(p1), proj(vec)), before)
    equal(prob(G, proj(U * vec)), before)
    equal(proj(read03 * vec).trace(), coherent)
    equal((proj(B[0] * vec).trace() + proj(B[3] * vec).trace()) / 2, r(5, 16))

print(json.dumps({
    "checks": checks,
    "arithmetic": "exact symbolic",
    "active_block_determinant": "1/3",
    "quiet_perp_first_tag3": str(weight),
    "conditional_order": ["calibrated", "phase_pi"],
    "direct_pass": ["1/2", "1/2"],
    "pass_after_additional_U": ["1", "0"],
    "pass_after_Q_G_pooling_then_U": ["1/2", "1/2"],
    "coherent_record_plus_03": ["9/16", "1/16"],
    "dephased_record_plus_03": ["5/16", "5/16"]
}, indent=2))
