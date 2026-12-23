"""Exact recovery checks. Run with Python 3 and SymPy. No archive modules required."""
import json
from sympy import Matrix, Rational as R, cos, sin, sqrt, eye, zeros, symbols, log, simplify, expand, I, integrate

checks = 0


def same(x, y):
    global checks
    if simplify(x - y) != 0:
        raise AssertionError((x, y))
    checks += 1


def proj(x):
    return x * x.H


# The selected source bit and the final rotation after the common inverse cancels.
angle = R(3, 5)
values = {kind: [] for kind in ("realized", "fixed0", "fixed1")}
for s in range(2):
    joint = zeros(2)
    for h in range(2):
        joint[h, h ^ s] = R(1, 2)
    for i in range(2):
        same(sum(joint.row(i)), R(1, 2))
        same(sum(joint.col(i)), R(1, 2))
        same(2 * joint[i, i ^ s], 1)
    for kind, probabilities in values.items():
        mean = 0
        for h in range(2):
            c = h if kind == "realized" else int(kind[-1])
            a = angle * (-1)**c
            U = Matrix([[cos(a), -sin(a)], [sin(a), cos(a)]])
            state = Matrix([1, (-1)**(h ^ s)]) / sqrt(2)
            p = proj(U * state)[0, 0]
            same(p, (1 - (-1)**(s ^ h ^ c) * sin(2 * angle)) / 2)
            mean += p / 2
        probabilities.append(simplify(mean))
for key, (a, b) in values.items():
    same(b - a, sin(2 * angle) if key == "realized" else 0)

# Positive-part integration of a polynomial with rational endpoints.
t, x, S = symbols('t x S', real=True)


def area(poly, v, left=0):
    q = expand(poly).as_poly(v).integrate().as_expr()
    return q.subs(v, 1) - q.subs(v, left)


data = {}
for d in range(2, 13):
    r = d - 1
    prior = r * (1 - t)**(r - 1)
    q = R(d, r**2) * (r - 1 + t)
    same(area(prior * q, t), 1)
    same(area(prior * (1 - t), t), R(r, d))
    same(area(prior * R(d, r) * (1 - t), t), 1)
    # In the rank-one calculation use x = 1-t, weighted density d*x**(d-1).
    same(integrate(d * x**(d - 1) * log(x), (x, 0, 1)), -R(1, d))
    if d == 2:
        same(simplify(t / (r - 1 + t)), 1)
        data[d] = {"minimum_tv": "0"}
        continue
    # In the projected space z is the first basis vector. Eigenvalues of
    # P_v P_u P_v on this space are t and r-1 copies of one.
    pw = R(d, r) * (1 - S * (t*x + 1 - x) / (r - 1 + t))
    qw = R(d, r) * (1 - S / r)
    delta = R(d, r**2) * (1 - t) * S * (r*x - 1) / (r - 1 + t)
    same(pw - qw, delta)
    same(q * delta, R(d**2, r**4) * (1 - t) * S * (r*x - 1))
    # Average of the previous ray's effect on the state is P_v/r.
    same((t/r + R(r-1, r)) / (r-1+t), R(1, r))
    density = (r - 1) * (1 - x)**(r - 2)
    cut = R(1, r)
    c = (1 - cut)**(r - 1)
    same(area(density, x), 1)
    same(area(density * (r*x - 1), x), 0)
    same(area(density, x, cut), c)
    same(area(density * (r*x - 1), x, cut), (1-cut)**r)
    same(area(r * S**r, S), R(r, d))
    # Directly integrate true and adjacent-pair acceptance, without making
    # a sign assumption about their difference.
    def accept(rule):
        f = area(density * rule, x, cut)
        g = area(r * S**(r-1) * f, S)
        return area(simplify(prior * q * g), t)
    D = (1 - cut)**r / r**2
    same(accept(qw), c)
    same(accept(pw), c + D)
    # Given v, let a competitor put mass m on w=v and put all the rest
    # on one fixed w perpendicular to v. X still has the same beta law
    # on the latter component because the first projected ray is uniform.
    m = symbols('m', real=True)
    same(m * c + (1-m) * area(density, x, cut), c)
    same(area(density * pw.subs(S, 1), x), qw.subs(S, 1))
    data[d] = {"minimum_tv": str(D), "last_ray_acceptance": str(c),
               "true_acceptance": str(c + D), "balanced_accuracy": str((1 + D)/2)}

# Check the trace formula directly in a complex basis at both signs of
# the contrast, at the threshold, on w=v, and at the aligned limit.
cases = 0
for d in (3, 4, 6):
    r = d - 1
    v, z, y = eye(d).col(0), I * eye(d).col(1), eye(d).col(2)
    Pv = eye(d) - proj(v)
    for T in (0, R(1, 3), 1):
        u = sqrt(T) * v + sqrt(1 - T) * z
        M = Pv * (eye(d) - proj(u)) * Pv
        same(M.trace(), r - 1 + T)
        for s in (0, R(2, 3), 1):
            for xx in (0, R(1, r), R(3, 4), 1):
                w = sqrt(1 - s)*v + sqrt(s)*(sqrt(xx)*z + sqrt(1 - xx)*y)
                E = R(d, r) * (eye(d) - proj(w))
                gap = (E * (M / M.trace() - Pv / r)).trace()
                same(gap, R(d, r**2) * (1 - T)*s*(r*xx - 1)/(r - 1 + T))
                cases += 1
print(json.dumps({"exact_checks": checks, "matrix_cases": cases,
                  "rotation_probabilities_by_s": {k:list(map(str, p)) for k,p in values.items()},
                  "triple": data}, indent=2))
