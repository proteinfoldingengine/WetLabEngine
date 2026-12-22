"""Check the scope of refinement control K10 with exact real matrices.

Run with Python and SymPy. Both examples specify A and an ensemble reference.
The first checks a four-dimensional counterexample. The second holds the
*global* reference and the reduced trace distance fixed across two pairs.
"""
import json
from sympy import Matrix, Rational, diag, eye, kronecker_product, sqrt, zeros, symbols, cos, sin, trigsimp

half = Rational(1, 2)


def reduced(x, m):
    """Partial trace over the second factor in lexicographic basis order."""
    return Matrix(2, 2, lambda i, j: sum(x[m*i+k, m*j+k] for k in range(m)))


def test_pair(u, v, m, expected):
    assert u.dot(u) == v.dot(v) == 1 and u.dot(v) == 0
    x, y = u*u.T, v*v.T
    assert x*x == x and y*y == y and x*y == zeros(2*m)
    mean = (x + y)/2
    # On the full algebra the mean has the support projection 2*mean.
    support = 2*mean
    assert support**2 == support
    assert (support*x).trace() == (support*y).trace() == 1

    # The trace-preserving expectation onto A = M_2 tensor I_m.
    lift = lambda t: kronecker_product(t, eye(m))
    expectation = lift(reduced(mean, m))/m
    assert reduced(mean, m) == diag(3, 1)/4
    # Distinct spectral values yield the two centralizer atoms in A.
    a, b = Rational(3, 4*m), Rational(1, 4*m)
    z = (expectation - b*eye(2*m))/(a-b)
    assert z == lift(diag(1, 0))
    atoms = (z, eye(2*m) - z)
    p, q = [[(atom*rho).trace() for atom in atoms] for rho in (x, y)]
    tv = sum(abs(pi-qi) for pi, qi in zip(p, q))/2
    delta = reduced(y - x, m)
    assert delta.trace() == 0 and delta**2 == eye(2)/4  # eigenvalues +/- 1/2
    assert x.trace() == y.trace() == 1 and tv == expected
    return mean, dict(reduced_difference=delta.tolist(), laws=[p, q],
                      reduced_trace_distance=half, central_TV=tv)


def main():
    _, small = test_pair(Matrix([1, 0, 0, 0]), Matrix([0, 1, 1, 0])/sqrt(2), 2, half)
    u = Matrix([1, 0, 0, 0, 0, 0])
    v = Matrix([0, sqrt(2), 0, 1, 0, 1])/2
    ref1, visible = test_pair(u, v, 3, half)
    ref2, invisible = test_pair((u+v)/sqrt(2), (u-v)/sqrt(2), 3, 0)
    assert ref1 == ref2
    # Exact coefficient test for all real rotations of the two sources.
    theta = symbols("theta", real=True)
    c, s = cos(theta), sin(theta)
    x, y = c*u+s*v, -s*u+c*v
    canon = lambda matrix: matrix.applyfunc(trigsimp)
    assert canon((x*x.T+y*y.T)/2-ref1) == zeros(6)
    reduced_gap = canon(reduced(x*x.T-y*y.T, 3))
    expected_gap = Matrix([[cos(2*theta),sin(2*theta)],
                           [sin(2*theta),-cos(2*theta)]])/2
    assert canon(reduced_gap-expected_gap) == zeros(2)
    assert canon(reduced_gap**2-eye(2)/4) == zeros(2)
    # The fixed two atoms read just the diagonal of this difference.
    assert trigsimp(reduced_gap[0,0]-cos(2*theta)/2)==0
    print(json.dumps(dict(counterexample=small, fixed_reference=[visible, invisible],
                          rotation="same mean, D_A = 1/2, TV = abs(cos(2 theta))/2"),
                     default=str, indent=2))


if __name__ == "__main__":
    main()
