"""Coordinator check of both nonzero-variance boundary cases using actual hulls."""
from sympy import Rational as Q, Matrix, eye, zeros, diag, trace, sqrt, simplify

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def check(numbers, hub, leaf, expected_p):
    d = [Q(x, sum(numbers)) for x in numbers]
    M = diag(*d)
    purity = trace(M*M)
    assert d[1] > d[2]
    F = diag(1, 1, 0, 0)
    average = zeros(4)
    total = 0
    for j in range(4):
        if j == hub:
            continue
        # Choose rays with common expectation equal to the target purity.
        q = (purity - d[hub]) / (d[j] - d[hub])
        assert 0 < q < 1
        for sign in (-1, 1):
            u = sqrt(1-q)*eye(4)[:, hub] + sign*sqrt(q)*eye(4)[:, j]
            assert (u.H*M*u)[0] == purity
            weight = d[j]/(2*q)
            total += weight
            average += weight*u*u.H
            if j != leaf:
                continue
            assert (u.H*F*u)[0] == expected_p
            v = (M - purity*eye(4))*u
            assert (v.H*v)[0] > 0
            t = v/sqrt((v.H*v)[0])
            X = (u*t.H+t*u.H).applyfunc(simplify)
            C = Matrix(2, 2, lambda a, b: sum(X[2*a+k, 2*b+k] for k in range(2)))
            partner = Matrix(2, 2, lambda a, b: sum(X[2*k+a, 2*k+b] for k in range(2)))
            assert C == zeros(2)
            assert trace(partner) == 0 and simplify(trace(partner**2)) == 2
    assert total == 1 and average == M
    print(f"p = {expected_p}: six rays, verified minimum, both signs, D_C = 0, partner distance = 1.")


if __name__ == "__main__":
    check([4, 2, 1, 1], 0, 1, 1)
    check([13, 13, 12, 6], 3, 2, 0)
