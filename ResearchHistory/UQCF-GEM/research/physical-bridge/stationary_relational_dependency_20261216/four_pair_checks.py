"""Exact four-spectrum reconstruction. Python 3 and SymPy only."""
from itertools import product
from sympy import I, Matrix, Rational as F, conjugate, expand, sqrt, symbols, trace


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def matrix(A, B, C, D, l, m, z, w):
    return Matrix([[A, l, m, z], [l, B, w, -m],
                   [m, conjugate(w), C, -l], [conjugate(z), -m, -l, D]])


def identities():
    A, B, C, D, l, m, x, y, u, v = symbols('A B C D l m x y u v', real=True)
    z, w = x+I*y, u+I*v
    Z, W = x*x+y*y, u*u+v*v
    H = matrix(A, B, C, D, l, m, z, w)
    base = A*B*C*D-(A*B+C*D)*l*l-(A*C+B*D)*m*m-A*D*W-B*C*Z+(l*l-m*m)**2+Z*W
    orient = l*l*(x*u+y*v)+m*m*(x*u-y*v)+l*m*((A+D)*u-(B+C)*x)
    require(expand(H.det()-base-2*orient) == 0, 'determinant identity')
    p3 = sum(t**3 for t in [A, B, C, D])+3*(A+B+C+D)*(l*l+m*m)
    p3 += 3*((A+D)*Z+(B+C)*W)-12*l*m*(x-u)
    require(expand(trace(H**3)-p3) == 0, 'third moment')
    require(expand(trace(H**2)-A*A-B*B-C*C-D*D-4*(l*l+m*m)-2*(Z+W)) == 0,
            'second moment')
    print('General symbolic second moment, third moment, determinant: PASS')


a, b = F(8, 67), F(59, 67)


def spectrum_data(H, g, k):
    # True reduced matrices using the partial-trace factors.
    def factors(t):
        return Matrix.diag(1, sqrt(t)), Matrix([[0, sqrt(1-t)], [0, 0]])
    from sympy import kronecker_product
    R = Matrix.zeros(4)
    for V, W in product(factors(g), factors(k)):
        K = kronecker_product(V, W)
        R += K*H*K.H
    return expand(trace(R**2)), expand(trace(R**3)), expand(R.det())


def recover(samples):
    grid = list(samples)
    T = Matrix([[1, g, k, g*k] for g, k in grid]).inv()

    def coefficients(values):
        return T*Matrix(values)

    P = []
    for (g, k), (p2, p3, det) in samples.items():
        p, q = a*g, b*k
        P.append((p2-(1-p-q)**2-p*p-q*q)/(2*g*k))
    c0, c1, c2, c3 = coefficients(P)
    d = sqrt(c3/2)
    L, M, U = c1/2+a*d, c2/2+b*d, c0-d
    Q, aux = [], []
    for (g, k), (p2, p3, det) in samples.items():
        p, q, t = a*g, b*k, g*k*d
        A, B, C, D = 1-p-q+t, q-t, p-t, t
        l2, m2 = g*g*k*L, g*k*k*M
        Q.append((p3-A**3-B**3-C**3-D**3-3*(l2+m2))/(3*g*k)-(A+D)*U)
        aux.append((g, k, A, B, C, D, l2, m2, det))
    h0, h1, h2, h3 = coefficients(Q)
    W = -h0
    Z, c = U-W, -h3/4-d*W
    Fvals = []
    for g, k, A, B, C, D, l2, m2, det in aux:
        base = A*B*C*D-(A*B+C*D)*l2-(A*C+B*D)*m2+(l2-m2)**2
        base += -g*k*(A*D*W+B*C*Z)+(g*k)**2*Z*W
        Fvals.append((det-base)/(2*(g*k)**2)+(A+D)*c)
    X, f1, f2, f3 = coefficients(Fvals)
    require(f3 == 4*d*X and h1 == 2*a*W and h2 == 2*b*W, 'redundancy')
    return d, L, M, Z, W, c, X, f1+2*a*X, f2+2*b*X


def main():
    identities()
    cases = [(80, 51, 2, 20, 0, 20, 0), (80, 51, 2, 0, 20, 0, -20),
             (80, 10, 10, 0, 20, 0, 20), (80, 10, 10, 0, 20, 0, -20),
             (70, 5, 4, 15, 10, 8, -2), (60, 3, 0, 2, 8, 6, 9),
             (60, 0, 3, 2, 8, 6, 9), (80, 0, 0, 0, 0, 0, 0),
             (0, 0, 0, 0, 0, 20, 20)]
    for case in cases:
        d, l, m, x, y, u, v = [F(t, 1340) for t in case]
        H = matrix(d, b-d, a-d, d, l, m, x+I*y, u+I*v)
        require(H.is_positive_semidefinite, 'admissible')
        expected = (d, l*l, m*m, x*x+y*y, u*u+v*v, l*m*(x-u), l*m*x,
                    l*l*(x*u+y*v), m*m*(x*u-y*v))
        for rows, cols in [([1, 16], [17, 33]), ([2, 3], [20, 21])]:
            grid = [(F(i*i, 1496), F(j*j, 11033)) for i, j in product(rows, cols)]
            results = recover({(g, k): spectrum_data(H, g, k) for g, k in grid})
            require(results == expected, ('reconstruction', case))
    print('9 states x 2 rectangles, 72 exact reductions: PASS')
    print('Two moment orders and determinant per pair, no supplied joint spectrum: PASS')


if __name__ == '__main__':
    main()
