"""Secondary audit by direct symbolic coefficient accumulation, standard library only.

The two input files must be beside this script. Every coefficient is an integer
after scaling by 16 times the common denominator. No sampled evaluations.
"""
from itertools import combinations_with_replacement
from pathlib import Path


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


class Poly(dict):
    """Sparse polynomials keyed by sorted tuples of variable indices."""
    def __add__(self, other):
        if isinstance(other, int):
            other = {(): other}
        y = Poly(self)
        for m, b in other.items():
            y[m] = y.get(m, 0) + b
            if not y[m]:
                del y[m]
        return y

    __radd__ = __add__

    def __neg__(self):
        return self * (-1)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if isinstance(other, int):
            if not other:
                return Poly()
            return Poly((m, a*other) for m, a in self.items())
        y = Poly()
        for m, a in self.items():
            for n, b in other.items():
                key = tuple(sorted(m+n))
                y[key] = y.get(key, 0) + a*b
                if not y[key]:
                    del y[key]
        return y

    __rmul__ = __mul__


def square(v):
    return sum(x*x for x in v)


def schur(A):
    """Schur complements scaled by positive previous pivots."""
    prev = 1
    while A:
        pivot = A[0][0]
        require(pivot > 0, "nonpositive principal minor")
        S = []
        for row in A[1:]:
            out = []
            for j in range(1, len(A)):
                q, rem = divmod(pivot*row[j] - row[0]*A[0][j], prev)
                require(rem == 0, "inexact elimination")
                out.append(q)
            S.append(out)
        A, prev = S, pivot


def read(filename):
    rows = iter(Path(__file__).with_name(filename).read_text(encoding="ascii").splitlines())

    def row(size):
        values = list(map(int, next(rows).split()))
        require(len(values) == size, "wrong row length")
        return values

    den, = row(1)
    require(den > 0, "invalid denominator")
    blocks = []
    for n in (63, 60, 9, 6, 9, 6, 9, 6, 9, 6):
        A = [[0]*n for _ in range(n)]
        for i in range(n):
            for j, a in enumerate(row(n-i), i):
                A[i][j] = A[j][i] = a
        schur(A)
        blocks.append(A)
    weight, = row(1)
    require(weight >= 0, "negative edge weight")
    multipliers = (row(10), row(10))
    require(next(rows, None) is None, "trailing data")
    return den, blocks, weight, multipliers


def mat(n, f):
    return [[f(i,j) for j in range(n)] for i in range(n)]


def mul(A, B):
    return mat(len(A), lambda i,j: sum(A[i][k]*B[k][j] for k in range(len(A))))


def contraction(A, B):
    # tr(A^T B), with no complex conjugation
    return sum(a*b for row, col in zip(A,B) for a,b in zip(row,col))


def trace_square(A):
    return sum(A[i][j]*A[j][i] for i in range(len(A)) for j in range(len(A)))


x = [Poly({(j,): 1}) for j in range(16)]
L, b, T1, T2, T3 = x[:5]
a = 4*L + 2*b
t = [3*u for u in x[2:5]]
d = x[5:7] + [-x[5]-x[6]]
h, r, z = x[7:10], x[10:13], x[13:16]
distance = 6*L-2*(T1+T2-T3)
native = [1,0,1,1,-1,0,0,-1,-1,1] + [0]*6

# A + iB = 2W for the Kraus coefficient matrix W.
A = mat(4, lambda i,j: Poly())
B = mat(4, lambda i,j: Poly())
A[0][0] = 2*a
for i in range(3):
    j, k = 1+(i+1)%3, 1+(i+2)%3
    A[0][i+1] = A[i+1][0] = t[i]-h[i]
    B[0][i+1], B[i+1][0] = -2*z[i], 2*z[i]
    A[i+1][i+1] = 6*L-a-2*d[i]
    A[j][k] = A[k][j] = 2*h[i]
    B[j][k], B[k][j] = -2*r[i], 2*r[i]

# Direct Kraus contraction in the symmetric equal-diagonal basis.
I = mat(3, lambda i,j: int(i == j))
K = [I] + [mat(3, lambda i,j: int(i != j and i != k and j != k)) for k in range(3)]


def apply(X, Y):
    """Real and imaginary parts of twice the raw branch applied to X+iY."""
    out = mat(3, lambda i,j: Poly())
    imag = mat(3, lambda i,j: Poly())
    for u in range(4):
        for v in range(4):
            R = mul(mul(K[u], X), K[v])
            S = mul(mul(K[u], Y), K[v])
            for i in range(3):
                for j in range(3):
                    out[i][j] += A[u][v]*R[i][j]-B[u][v]*S[i][j]
                    imag[i][j] += B[u][v]*R[i][j]+A[u][v]*S[i][j]
    return out, imag


FR, FI = apply(I, mat(3, lambda i,j: 0))
GR, GI = apply(FR, FI)
require(not (contraction(FR,GI)+contraction(FI,GR)), "imaginary repeat term")
loss8 = contraction(FR,GR)-contraction(FI,GI)-8*1458*L*L*L

# 16 times the edge inequality. 2H is built using the rank-two factorization
# H = v w^T + w v^T, v=(1,1/2,0,0), w=(0,0,1,1).
v2, w = [2,1,0,0], [0,0,1,1]
H2 = mat(4, lambda i,j: v2[i]*w[j]+w[i]*v2[j])
P2 = mat(4, lambda i,j: (32 if i == 0 else 8)*L*int(i == j)-A[i][j])
edge16 = (trace_square(mul(P2,H2))-trace_square(mul(B,H2))
          +16*((t[1]+t[2])*(t[1]+t[2])-72*L*L))


def lift(G, which):
    """Expand the reduced Gram matrix by integer congruence."""
    J = [[] for _ in range(64)]
    for col in range(len(G)):
        index = col + (1 if which == 0 else 4)
        p, u = divmod(index, 4)
        J[index].append((col, 1))
        row = 0 if which == 0 else u
        factor = [1,1,1,-1][u] if which == 0 else 1
        if native[p]:
            J[row].append((col, -native[p]*factor))
    return mat(64, lambda i,j: sum(c*e*G[k][l] for k,c in J[i] for l,e in J[j]))


def pencil8(G, which):
    """Contract the lifted Gram matrix against 8 times the Hermitian pencil."""
    M = lift(G, which)
    scale = [1,2,2,2]
    R = mat(4, lambda i,j: scale[i]*scale[j]*A[i][j])
    S = mat(4, lambda i,j: scale[i]*scale[j]*B[i][j])
    if which:
        R = mat(4, lambda i,j: 32*L*int(i == j)-R[i][j])
        S = mat(4, lambda i,j: -S[i][j])
    result = Poly()
    for p in range(16):
        for q in range(16):
            # Real part of conjugate(phase[p]) * pencil * phase[q].
            # Phase is 1 on coordinates 0..9 and i on 10..15.
            if (p < 10) == (q < 10):
                sign, part = 1, R
            else:
                sign, part = (1 if p >= 10 else -1), S
            coefficient = sum(M[4*p+i][4*q+j]*part[i][j]
                              for i in range(4) for j in range(4))
            result += sign*x[p]*x[q]*coefficient
    return result


def quad(G, y):
    return sum(G[i][j]*a*b for i,a in enumerate(y) for j,b in enumerate(y))


def audit(filename, constant16):
    den, blocks, weight, multipliers = read(filename)
    require((weight == 0) == (constant16 == 2), "unexpected edge weight")
    left = den*(2*loss8 - constant16*L*L*distance)
    right = 2*(pencil8(blocks[0], 0) + pencil8(blocks[1], 1))
    centered = [x[i]-native[i]*L for i in range(1,10)]
    for i, form in enumerate((L, T1-T2, T2-T3, T2+T3)):
        right += 16*form*(quad(blocks[2+2*i],centered)+quad(blocks[3+2*i],x[10:]))
    for row, eq in zip(multipliers, (square(x[2:5])-3*L*L, square(d)-2*square(r))):
        right += 16*eq*sum(a*b for a,b in zip(row,x[:10]))
    right += weight*distance*edge16
    require(left == right, "polynomial mismatch: " + str(list((left-right).items())[:5]))
    keys = set(combinations_with_replacement(range(16),3))
    require(set(left).issubset(keys) and len(keys) == 816, "wrong degree")
    print(filename, "10 positive definite blocks and all 816 cubic coefficients verified")


if __name__ == "__main__":
    audit("single.txt", 2)
    audit("joint.txt", 80)
