"""Symbolic continuation of the fixed-reference pairs in replay_k10.py."""
from sympy import Matrix, eye, sqrt, diag, simplify, symbols, zeros
from replay_k10 import reduced


def check():
    # Rational unit-circle parametrization. Each t in [0,sqrt(2)-1]
    # gives cos(theta),sin(theta) with 0 <= theta <= pi/4.
    t = symbols('t', real=True)
    c, s = (1 - t**2)/(1 + t**2), 2*t/(1 + t**2)
    a, b = c**2 - s**2, 2*c*s
    u = Matrix([1, 0, 0, 0, 0, 0])
    v = Matrix([0, sqrt(2), 0, 1, 0, 1])/2
    p, q = c*u + s*v, -s*u + c*v
    frame = Matrix.hstack(p, q)
    assert simplify(frame.T * frame) == eye(2)
    mean, delta = (p*p.T + q*q.T)/2, q*q.T - p*p.T
    assert simplify(mean - (u*u.T + v*v.T)/2) == zeros(6)
    assert simplify(reduced(mean, 3)) == diag(3, 1)/4
    reduced_delta = reduced(delta, 3)
    assert simplify(reduced_delta + Matrix([[a, b], [b, -a]])/2) == zeros(2)
    assert simplify(reduced_delta**2) == eye(2)/4
    assert a.subs(t, 0) == 1 and simplify(a.subs(t, sqrt(2)-1)) == 0
    print("Constant mean, reduced trace distance 1/2, central TV = abs(c² - s²)/2.")


if __name__ == '__main__':
    check()
