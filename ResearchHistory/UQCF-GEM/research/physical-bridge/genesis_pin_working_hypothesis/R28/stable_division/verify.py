"""Exact finite checks and rational bounds. Python 3, SymPy."""
from itertools import combinations
from sympy import (I, Matrix, Rational as Q, diag, expand, eye, kronecker_product as kron,
                   sqrt, trace, zeros)

if not __debug__:
    raise RuntimeError("This replay needs assertions enabled.")


def clean(z):
    return z.applyfunc(expand) if hasattr(z, "rows") else expand(z)


def eq(x, y):
    d = clean(x-y)
    assert d == (zeros(*d.shape) if hasattr(d, "rows") else 0), d


def pr(x):
    return clean(x*x.H)


def bloch(A):
    a = [Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1)]
    return Matrix([expand(trace(P*A)/sqrt(2)) for P in a])


def distinct(values):
    for x, y in combinations(values, 2):
        assert expand(x-y).is_zero is False, (x, y)


def family(orthogonal):
    w = (-1 + I*sqrt(3))/2
    R = diag(1, w)
    T = Matrix([[1, sqrt(2)], [sqrt(2), -1]])/sqrt(3)
    states = []
    K = zeros(3)
    for U in [eye(2)] + [clean(R**j*T) for j in range(3)]:
        for k in range(3):
            u = clean((sqrt(3)*kron(U[:, 0], eye(2)[:, 0]) +
                       w**k*kron(U[:, int(orthogonal)], eye(2)[:, 1]))/2)
            P = pr(u)
            eq(trace(P), 1)
            states.append(u)
            a, b = (P.extract(s, s) for s in ([0, 2], [1, 3]))
            K += bloch(b)*bloch(a).T/12
    target = (-1 if orthogonal else 1)*eye(3)/32
    eq(K, target)
    K = clean(K)
    eq(K.det(), target.det())
    eq(K.T*K, eye(3)/1024)
    eq(abs(trace(K)), Q(3, 32))
    eq(abs(trace(diag(1, -1, -1)*K)), Q(1, 32))
    M = clean(sum(map(pr, states), zeros(4))/12)
    eq(M, diag(3, 1, 3, 1)/8)
    for u in states:
        eq((u.H*M*u)[0], Q(5, 16))
        eq((u.H*M*M*u)[0]-Q(5, 16)**2, Q(3, 256))
    eq(2*Q(3, 16)*Q(1, 4)/(sqrt(3)/16), sqrt(3)/2)

    # Score changes after moving one ray, scaled by 12 times its squared norm.
    original, others = states[0], states[1:]
    assert Matrix.hstack(*others).rank() == 4
    h = Matrix([1, 2+I, 3-I, -2+I])
    eq((h.H*h)[0], 21)
    for direction in (h, clean(original+h/10**7)):
        N = expand((direction.H*direction)[0])
        X = clean(pr(direction)-N*pr(original))
        changes = [expand((v.H*X*v)[0]) for v in others]
        distinct(changes + [expand(sum(changes))])
        for v, z in combinations([direction]+others, 2):
            overlap = expand((v.H*z)[0])
            assert expand(overlap*overlap.conjugate()).is_zero is False
    print(("Orthogonal" if orthogonal else "Equal") +
          " partners: K = " + ("-" if orthogonal else "+") +
          "I/32. Optimal score 3/32. Witness sqrt(3)/2.")
    print("  Both score tests: 12 distinct, all 66 overlaps nonzero. Unmoved span 4.")


def bounds():
    # Conservative rational upper bounds, not parameters of the selector.
    delta = Q(1, 10**6)
    eta = Q(3, 2000)
    gap = Q(1, 4)
    assert 2*delta < eta**2 and gap-2*eta == Q(247, 1000)
    alpha = eta/(gap-eta)
    Delta = Q(9, 1000)
    assert 2*alpha**2 < (Delta-delta)**2
    assert delta + alpha < Q(7, 1000)
    sigma = Q(1, 32)
    assert Delta < sigma and 2*Delta/(2*sigma-Delta) < Q(34, 100)
    z = Q(183, 1000)
    assert Q(757, 1000)*Q(243, 1000) > z
    assert 4*z/(1+eta**2/(z*(gap-2*eta)**2)) > Q(85, 100)**2
    assert Q(5, 10**7-5) < delta
    print("For maximum ray distance <= 1/1000000: gap > 247/1000,")
    print("  K change < 9/1000, aligned rotation change < 34/100,")
    print("  every crossing distance > 85/100 in every nearest division.")


def controls():
    for K, choices in [(diag(2, 1, 0), [eye(3), diag(-1, -1, 1)]),
                       (diag(1, 0, 0), [eye(3), diag(1, -1, -1),
                                      Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])])]:
        for O in choices:
            eq(O.T*O, eye(3))
            eq(O.det(), 1)
            eq(abs(trace(O.T*K)), trace(K))
    print("Rank-two and rank-one competing optima checked.")


if __name__ == "__main__":
    family(False)
    family(True)
    bounds()
    controls()
    print("All exact checks passed.")
