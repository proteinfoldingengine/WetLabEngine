"""Symbolic checks for PHASE_SPECTRUM.md. Python 3 and SymPy only."""
from sympy import I, Matrix, conjugate, expand, eye, symbols


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def zero(expr, label):
    require(expand(expr) == 0, label)


def norm2(value):
    return value*conjugate(value)


def char(H, q):
    poly = H.charpoly()
    return poly.as_expr().subs(poly.gen, q)


def make(d, alpha, beta, l, m, z, w):
    return Matrix([[d, l, m, z], [l, d+alpha, w, -m],
                   [m, conjugate(w), d+beta, -l], [conjugate(z), -m, -l, d]])


def pt(A):
    return Matrix(4, 4, lambda i, j: A[i-i%2+j%2, j-j%2+i%2])


def symbolic():
    d, alpha, beta, l, m, x, y, u, v, q = symbols(
        'd alpha beta l m x y u v q', real=True)
    s, D = l*l+m*m, l*l-m*m
    Z, W = x*x+y*y, u*u+v*v
    tau, K = alpha+beta, alpha*beta
    A = make(d, alpha, beta, l, m, x+I*y, u+I*v)
    P = char(A-d*eye(4), q)
    Q = char(pt(A)-d*eye(4), q)
    expected = (q**4-tau*q**3+(K-2*s-Z-W)*q**2
                +(tau*(s+Z)+4*l*m*(x-u))*q
                + D**2-Z*(K-W)+2*s*x*u+2*D*y*v-2*l*m*tau*x)
    zero(P-expected, 'characteristic polynomial')
    zero(Q-P-(tau*(W-Z)-8*l*m*(x-u))*q-K*(Z-W)-2*l*m*tau*(x-u),
         'partial transpose')
    B = (P.coeff(q, 0)-D**2+Z*(K-W))/2
    zero(B.subs(l, 0)-m*m*(x*u-y*v), 'L absent')
    zero(B.subs(m, 0)-l*l*(x*u+y*v), 'M absent')
    zero((B-s*x*u+l*m*tau*x)**2-D**2*(Z-x*x)*(W-u*u), 'elimination')
    zero(s*s-D*D-4*l*l*m*m, 'quartic leading coefficient')
    R = A*A
    zero(norm2(R[0, 3])-4*d*d*Z-4*l*l*m*m+8*d*l*m*x, 'first squared entry')
    zero(norm2(R[0, 1])-((2*d+alpha)*l+m*(u-x))**2-m*m*(v+y)**2,
         'second squared entry')
    print('Exact polynomial, partial transpose, elimination, missing entries, squared entries: PASS')


def compare(l, m, first, second, equal_first):
    # All entries below are scaled by 1340. The trace fixes the scale.
    A, B = [make(80, 1020, 0, l, m, z, w)
            for z, w in (first, second)]
    for H in (A, B):
        require(H.trace() == 1340 and H == H.H, 'Hermitian and trace')
        require(all(H[i, i] > sum(abs(H[i, j]) for j in range(4) if j != i)
                    for i in range(4)), 'strict diagonal dominance')
    require(A.applyfunc(abs) == B.applyfunc(abs), 'entry magnitudes')
    q = symbols('q')
    zero(char(A, q)-char(B, q), 'spectrum')
    zero(char(pt(A), q)-char(pt(B), q), 'partial-transpose spectrum')
    j = [norm2((H*H)[0, 3]).expand() for H in (A, B)]
    k = [norm2((H*H)[0, 1]).expand() for H in (A, B)]
    require((j[0] == j[1]) == equal_first and (k[0] != k[1]) == equal_first, 'phase resolution')
    print(f'L={l}, M={m}, equal spectra and partial-transpose spectra, '
          f'1340^4 J = {j}, 1340^4 J2 = {k}')


if __name__ == '__main__':
    symbolic()
    compare(51, 2, (20, 20), (20*I, -20*I), False)
    compare(10, 10, (20*I, 20*I), (20*I, -20*I), True)
    print('PASS')
