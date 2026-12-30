"""Exact controls for the preservation theorem. Python 3 and SymPy. Run without -O."""
from itertools import combinations, product
from sympy import I, Matrix as M, Rational as Q, diag, eye, expand, sqrt, symbols, zeros
from sympy import kronecker_product as kron

if not __debug__:
    raise RuntimeError("assertions required")
PARENT = "e59528e7ec106cf155712c65f99b078adf8445ca"
X, Y, Z = [eye(3)[:, j] for j in range(3)]
vectors = (X, Y, Z, -(2*X+3*Y+6*Z)/7)
edges = list(combinations(range(4), 2))
diffs = [vectors[i]-vectors[j] for i, j in edges]
axes = diffs+[Z]
params = [(Q(3, 4), Q(1, 4)), (Q(1, 2), Q(1, 2))]
overlaps = [0, Q(3, 5), 1]

def sq(v):
    return v.dot(v)

def sigma(v):
    x, y, z = v
    return M([[z, x-I*y], [x+I*y, -z]])

def simple(A):
    return A.applyfunc(expand)

def valid(V):
    return V.shape == (8, 4) and simple(V.H*V) == eye(4)

def rejected(f, *args):
    try:
        f(*args)
    except AssertionError:
        return
    raise ValueError("bad control accepted")

def check_V(V):
    assert valid(V)

def witness(d, t):
    s = sigma(d)/sqrt(sq(d))
    P = (eye(4)+diag(s, -s))/2
    V = kron(P, M([1, 0]))+kron(eye(4)-P, M([t, sqrt(1-t*t)]))
    check_V(V)
    if t == 1:
        assert V == kron(eye(4), M([1, 0]))
    return V

def ratios(V, delta, p, q, d2):
    W = simple(V*delta*V.H)
    A = simple(W[::2, ::2]+W[1::2, 1::2])
    B = simple(sum((W[i:i+2, i:i+2] for i in range(0, 8, 2)), zeros(2)))
    assert A[:2, 2:] == zeros(2) and A[2:, :2] == zeros(2)
    L, R = A[:2, :2], A[2:, 2:]
    assert all(T.trace() == 0 and T == T.H for T in [L, R, B])
    # For a traceless Hermitian 2x2 block, the squared half trace norm is tr(T^2)/2.
    a = expand(8*(L*L).trace()/(p*p*d2))
    assert a == expand(8*(R*R).trace()/(q*q*d2))
    b = expand(8*(B*B).trace()/((p+q)**2*d2))
    return (a, b)

assert all(sq(v) == 1 for v in vectors)
assert len(set(edges)) == 6
assert all(sq(u.cross(v)) > 0 for u, v in combinations(diffs, 2))
sets = {}
for count in range(7):
    for idx in combinations(range(6), count):
        H = sum((eye(3)-diffs[j]*diffs[j].T/sq(diffs[j]) for j in idx), zeros(3))
        sets[tuple(edges[j] for j in idx)] = 3-H.rank()
by_mask = {}
for mask in range(64):
    selected = tuple(e for j, e in enumerate(((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)))
                     if mask & (1 << j))
    by_mask[selected] = (3, 1, 0)[min(2, len(selected))]
assert sets == by_mask
print("Exact preservation subsets 64. Free 1, line 6, forced silence 57. Nonparallel pairs 15.")
g = M(symbols("x y z", real=True))
for n, i, j in product(axes, (-1, 1), (-1, 1)):
    par = n*g.dot(n)/sq(n)
    assert expand(sq(i*par+j*(g-par))-sq(g)) == 0
print("Pythagoras 28 symbolic sign and axis checks.")
rows = []
for i, d in enumerate(axes):
    for t in overlaps:
        V = witness(d, t)
        for p, q in params:
            rho = [(eye(4)+diag(p*sigma(v), -q*sigma(v)))/4 for v in vectors]
            assert all(R.trace() == 1 and R == R.H for R in rho)
            for e, (u, v) in enumerate(edges):
                rows.append(((i,t,p,q,u,v), ratios(V, rho[u]-rho[v], p,q,sq(diffs[e]))))

# Independent trigonometric predictions in integer coordinates with an explicit edge list.
points = [M(v) for v in [(7,0,0),(0,7,0),(0,0,7),(-2,-3,-6)]]
pairs = ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))
reference = [points[i]-points[j] for i,j in pairs]+[M([0,0,7])]
expected = {}
for (u,v), (p,q), t, i in product(pairs, [(Q(1,2),Q(1,2)),(Q(3,4),Q(1,4))],
                                 [1,Q(3,5),0], range(7)):
    n, k = reference[i], points[u]-points[v]
    sin2 = sq(n.cross(k))/(sq(n)*sq(k))
    expected[i,t,p,q,u,v] = (1-(1-t*t)*sin2, (1-t*t)*(1-sin2))

def validate(records, parent, coverage):
    assert parent == PARENT and coverage == len(expected) == len(records) == 252
    assert len(dict(records)) == len(records) and dict(records) == expected

validate(rows, PARENT, 252)
data = dict(rows)
for p,q in params:
    for i in [0,1]:
        assert data[i,0,p,q,1,2][1] == Q(1,4)
    assert data[0,Q(3,5),p,q,0,1] == (1,Q(16,25))
    assert data[0,Q(3,5),p,q,0,2][0] == Q(13,25)
print("21 isometries, 252 exact marginal pairs. Independent row identities and values match.")
print("Triangle deletions give leakage 1/2 on yz. Retain xy=1, xz=sqrt(13)/5, leak xy=4/5.")
rejected(validate, rows[1:], PARENT, 252)
rejected(validate, rows+[rows[0]], PARENT, 252)
rejected(validate, rows[1:]+[rows[1]], PARENT, 252)
rejected(validate, [(rows[0][0],(-1,0))]+rows[1:], PARENT, 252)
rejected(check_V, 2*V)
rejected(validate, rows, "0"*40, 252)
rejected(validate, rows, PARENT, 251)
print("Seven rejections. Missing, duplicate, substitution, value, nonisometry, parent, coverage.")
