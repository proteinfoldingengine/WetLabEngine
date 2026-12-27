"""Exact interval proof using raw Gram products. Python 3, standard library only."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

center = [Q(x) for x in Path(__file__).with_name("center.txt").read_text().split()]
radius = Q(1,10**14)
DET_FLOOR = Q(1,500)
PREWEIGHT_FLOOR = Q(3,20)
U_FLOOR = Q(21,50)
GAP_FLOOR = Q(9,50)
N = 12
assert len(center) == N and radius > 0


def inverse(A):
    """Exact Gauss-Jordan, requiring every pivot."""
    n = len(A)
    B = [list(map(Q, row)) + [Q(i == j) for j in range(n)]
         for i, row in enumerate(A)]
    for j in range(n):
        k = next(i for i in range(j, n) if B[i][j])
        B[j], B[k] = B[k], B[j]
        B[j] = [a / B[j][j] for a in B[j]]
        for i in range(n):
            if i != j:
                B[i] = [a - B[i][j]*b for a, b in zip(B[i], B[j])]
    return [row[n:] for row in B]


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = self.lo if hi is None else Q(hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        b = as_interval(other)
        return Interval(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        b = as_interval(other)
        if self.lo == self.hi == 0 or b.lo == b.hi == 0:
            return zero
        p = (self.lo*b.lo, self.lo*b.hi, self.hi*b.lo, self.hi*b.hi)
        return Interval(min(p), max(p))

    __rmul__ = __mul__

    def mag(self):
        return max(abs(self.lo), abs(self.hi))

    def point(self):
        assert self.lo == self.hi
        return self.lo


zero = Interval(0)


def as_interval(x):
    return x if isinstance(x, Interval) else Interval(x)


class Jet:
    """Enclose the value and all twelve real partial derivatives on a box."""
    def __init__(self, value, gradient=(zero,)*N):
        self.val = as_interval(value)
        self.grad = gradient

    def __add__(self, other):
        b = other if isinstance(other, Jet) else Jet(other)
        return Jet(self.val+b.val, tuple(u+v for u, v in zip(self.grad, b.grad)))

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.val, tuple(-u for u in self.grad))

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        b = other if isinstance(other, Jet) else Jet(other)
        return Jet(self.val*b.val, tuple(u*b.val + self.val*v
                                         for u, v in zip(self.grad, b.grad)))

    __rmul__ = __mul__


# Complex numbers as real/imaginary pairs.
def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def sub(x, y):
    return x[0]-y[0], x[1]-y[1]


def sq(x):
    return x[0]*x[0]+x[1]*x[1]


def conj(x):
    return x[0], -x[1]


def linear(terms):
    pairs = [(c*x[0], c*x[1]) for c, x in terms]
    return sum(z[0] for z in pairs), sum(z[1] for z in pairs)


W = [[1, Q(4,5), Q(1,2), Q(1,3), Q(1,3)],
     [Q(4,5), 1, Q(2,5), Q(1,3), Q(1,3)],
     [Q(1,2), Q(2,5), 1, Q(1,3), Q(1,3)],
     [Q(1,3)]*3+[1, Q(1,9)],
     [Q(1,3)]*3+[Q(1,9), 1]]
Winv = inverse(W)
norms = (1, 5, 2, 3, 3)
labels = range(5)


def normalized_det2(X, Y, i, j, k):
    # Each unnormalized column has first coordinate 1. Subtract column i.
    z = sub(mul(sub(X[j], X[i]), sub(Y[k], Y[i])),
            mul(sub(X[k], X[i]), sub(Y[j], Y[i])))
    return sq(z) * Q(1, norms[i]*norms[j]*norms[k])


def evaluate(rad):
    basis = tuple(tuple(Interval(i == j) for j in range(N)) for i in range(N))
    A,B,C,D,E,F,G,H,I,J,K,u = [
        Jet(Interval(c-rad, c+rad), basis[i]) for i,c in enumerate(center)]
    X = [(0,0), (1,0), (A,B), (D,E), (H,I)]
    Y = [(0,0), (0,0), (C,0), (F,G), (J,K)]
    # The actual a column has first coordinate 2. For the area test only,
    # divide it by 2, then account for the factor 4 in its squared determinant.
    first = (1,2,1,1,1)
    R = [[linear([(first[i]*first[j], (1,0)),
                  (1, mul(conj(X[i]), X[j])), (1, mul(conj(Y[i]), Y[j]))])
          for j in labels] for i in labels]
    eqs = [R[i][i][0] - norms[i] for i in (2,3,4)]
    eqs += [sq(R[i][j]) - W[i][j]*norms[i]*norms[j]
            for i,j in combinations(range(1,5),2)]
    # Rays are ordered h, a, y, b, z. Preweights are not normalized.
    w = [sum(row) + (row[0]+row[1])*u for row in Winv]

    def moments(weights):
        # Raw Gram R, B=diag(weights/norms), q_i=(R B R B R)_ii/norms[i].
        Bdiag = [weights[i]*Q(1,norms[i]) for i in labels]
        return [sum(Bdiag[j]*Bdiag[k]*mul(mul(R[i][j], R[j][k]), R[k][i])[0]
                    for j in labels for k in labels)*Q(1,norms[i]) for i in labels]

    q = moments(w)
    eqs.extend([q[1]-q[0], q[3]-q[2], q[4]-q[2]])
    assert len(eqs) == N
    if rad:
        assert min(t.val.lo for t in w) > PREWEIGHT_FLOOR and u.val.lo > U_FLOOR
        first_m = [sum(W[i][j]*w[j] for j in labels) for i in labels]
        # The normalized first-moment gap divides the difference by sum(w).
        assert first_m[0].val.lo - first_m[2].val.hi > GAP_FLOOR * sum(t.val.hi for t in w)
        for i in labels:
            assert first_m[i].grad[-1].point() == int(i in (0,1))
            assert sum(W[i][j]*sum(Winv[j]) for j in labels) == 1
        X[1] = (Q(1,2),0)
        triples = list(combinations(labels,3))
        dets = [normalized_det2(X,Y,*t).val * (4 if 1 in t else 1) for t in triples]
        assert len(dets) == 10 and min(d.lo for d in dets)>DET_FLOOR
        # Duplicating h in place of y must violate the triple test.
        assert normalized_det2([*X[:2], X[0], *X[3:]], [*Y[:2], Y[0], *Y[3:]], 0,1,2)==0
        # Uniform first moments alone do not force uniform second moments.
        w0 = [sum(row) for row in Winv]
        assert min(w0)>0
        tied = moments(w0)
        assert max(qi.val.lo for qi in tied)>min(qi.val.hi for qi in tied)
    return eqs


f = evaluate(0)
box = evaluate(radius)
M = inverse([[g.point() for g in fi.grad] for fi in f])
residual = max(abs(sum(row[j]*f[j].val.point() for j in range(N))) for row in M)


def contraction(B):
    return max(sum((Interval(i==k)-sum(row[j]*box[j].grad[k] for j in range(N))).mag()
                   for k in range(N)) for i,row in enumerate(B))


bound = contraction(M)
assert bound < Q(1,2) and residual < radius/2
assert residual + radius*bound < radius
assert contraction([[0]*N for _ in range(N)]) == 1
print("PASS exact Gram interval contraction < 1/2, displacement < radius/2.")
print("PASS all 10 squared normalized determinants >", DET_FLOOR)
print(f"PASS unnormalized preweights > {PREWEIGHT_FLOOR}, u > {U_FLOOR}, classes {{h,a}} and {{y,b,z}}.")
print("PASS normalized first-moment gap >", GAP_FLOOR)
print("PASS rejecting controls: singular preconditioner, duplicate ray, first moments only.")
