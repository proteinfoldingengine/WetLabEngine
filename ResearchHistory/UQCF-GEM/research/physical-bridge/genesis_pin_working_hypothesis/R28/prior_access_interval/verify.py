"""Exact finite controls for working R28 section 5.10.14.3. Run without -O."""
from itertools import combinations, product
from sympy import (I, Matrix, Rational as Q, diag, eye, expand, kronecker_product as K,
                   prod, simplify, sqrt, symbols, zeros)

if not __debug__:
    raise RuntimeError("assertions required")


def ket(n, j):
    return eye(n)[:, j]


def vec(*digits):
    return K(*(ket(2, j) for j in digits))


def outer(v):
    return v * v.H


def check(x, y):
    assert (x-y).applyfunc(lambda v: simplify(expand(v))).is_zero_matrix, (x, y)


def reduce_to(v, dims, kept):
    other = [j for j in range(len(dims)) if j not in kept]
    def index(bits, sites):
        k = 0
        for j in sites:
            k = dims[j]*k + bits[j]
        return k
    m = zeros(prod(dims[j] for j in kept), prod(dims[j] for j in other))
    for i, bits in enumerate(product(*(range(n) for n in dims))):
        m[index(bits, kept), index(bits, other)] = v[i]
    return (m*m.H).applyfunc(expand)


def branch_pair(v, dims, x, a):
    m = reduce_to(v, dims, [x, a])
    pair = [2*m[:2, :2], 2*m[2:, 2:]]
    assert all(simplify(r.trace()-1) == 0 for r in pair)
    return pair


Z, Y = diag(1, -1), Matrix([[0, -I], [I, 0]])
id2 = eye(2)
cs0, cs1, cs2, cs3 = (1, 0), (2/sqrt(5), 1/sqrt(5)), (1/sqrt(2), 1/sqrt(2)), (0, 1)
b, z = [(ket(5, 0)+sqrt(2)*ket(5, j))/sqrt(3) for j in [1, 2]]
P = outer(ket(5, 0))
delta = outer(b)-outer(z)
assert (b.dot(b), z.dot(z), b.dot(z)) == (1, 1, Q(1, 3))
assert [(P*outer(v)).trace() for v in [b, z]] == [Q(1, 3)]*2
lam = sqrt(8)/3
assert delta.eigenvals() == {lam: 1, -lam: 1, 0: 3}
phase = eye(5)+(I-1)*P
check(phase.H*phase, eye(5))
assert phase*delta*phase.H != delta
for v in [b, z]:
    assert (P*outer(phase*v)).trace() == Q(1, 3)
pos = (delta*delta/lam**2 + delta/lam)/2
check(pos*pos, pos)
assert pos.trace() == 1 and simplify((pos*delta).trace()-lam) == 0
# A real Householder rotation aligns the positive ray with the readout.
u = (pos*ket(5, 0)).normalized()
R = eye(5)-2*outer((u-ket(5, 0)).normalized())
check(R.H*R, eye(5))
check(R.H*P*R, pos)
print("twins: d = 0, B = sqrt(8)/3, moving blind phase and attaining return verified")

r0, r1 = diag(4, 3, 2, 1)/10, diag(1, 1, 3, 5)/10
assert r0.trace() == r1.trace() == 1
d = r0-r1
p = outer(ket(4, 2))
ranks = sorted(m.rank() for m in [zeros(4), p, eye(4)-p, eye(4)])
scores = [max(sum(d[j, j] for j in js) for js in combinations(range(4), k)) for k in range(5)]
assert ranks == [0, 1, 3, 4] and scores == [0, Q(3,10), Q(1,2), Q(2,5), 0]
T = eye(4)[:, [0, 1, 3, 2]]
assert abs((p*d).trace()) == Q(1,10) and abs((p*T*d*T.H).trace()) == Q(2,5)
check(T.H*T, eye(4))
print("mixed: d = 1/10, B = 2/5, unrestricted = 1/2, rank-2 optimum inaccessible")

# Stationary effect family in C,X,A,B order. Verify coefficients of ALL effects.
def data(x, a, j):
    return K(vec(x, a), ket(3, j))


low = (data(0,0,2)+data(0,1,0)+data(1,1,2)+data(1,0,1))/2
high = [(data(0,0,j)+data(1,1,j))/sqrt(2) for j in range(2)]
cols = Matrix.hstack(low/sqrt(2), high[0]/2, high[1]/2)
check(cols.H*cols, diag(2,1,1)/4)
l0, l1 = branch_pair(low, [2,2,3], 0, 1)
check(l0, id2/2)
check(l1, id2/2)
assert low[:6, :].dot(low[6:, :]) == 0
a, b1, b2, cr, ci, dr, di, fr, fi = symbols("a b1 b2 cr ci dr di fr fi", real=True)
c, e, f = cr+I*ci, dr+I*di, fr+I*fi
E = Matrix([[a, c, e], [c.conjugate(), b1, f], [e.conjugate(), f.conjugate(), b2]])
w = b1+b2
joint = cols*E.T*cols.H
m = [Matrix(2, 2, lambda i,j: sum(joint[6*x+3*i+k,6*x+3*j+k] for k in range(3))) for x in range(2)]
assert all(simplify(8*v.trace()-2*a-w)==0 for v in m)
off = c-e.conjugate()
check(8*(m[0]-m[1]), Matrix([[w, off], [off.conjugate(), -w]]))
check((8*(m[0]-m[1]))**2, (w**2+off*off.conjugate())*id2)
assert simplify(8*(m[0][0,0]+m[1][1,1])-2*a-2*w) == 0
print("stationary effect family: 9 real coefficients, balanced X, unique blind ray, exact contrast verified")

# Independent three-context controls with common middle.
swap = eye(4)[:, [0, 2, 1, 3]]
first = (vec(0,0,0)+vec(1,1,0))/sqrt(2)
mid = K(id2, swap)*first
for alt in [False, True]:
    us = [K(id2, swap), K(id2,id2,Z) if alt else K(id2,Z,id2)*K(id2,swap)]
    states = [first, mid, us[1]*mid]
    history = Matrix.vstack(*states)/sqrt(3)
    check(history.H*history, eye(1))
    G = zeros(24)
    for j, U in enumerate(us):
        check(U.H*U, eye(8))
        D = K(ket(3,j), eye(8))-K(ket(3,j+1), U)
        rev = K(ket(3,j+1), eye(8))-K(ket(3,j), U.H)
        check(rev, -D*U.H)
        check(rev*rev.H, D*D.H)
        G += D*D.H
    check(G*history, zeros(24,1))
    score = []
    for v in states:
        m0, m1 = branch_pair(v, [2,2,2], 0, 1)
        check(m0-m1, Z*(m0-m1)[0,0])
        score.append((1+abs((m0-m1)[0,0]))/2)
    half = Q(1,2)
    assert score == [1, half, half if alt else 1]
    assert min(score[::2]) == (half if alt else 1) and min(score) == half
    print("clock: scores", score, "both orientations and stay control verified")

# Five-qubit write control in X,S,A,B,R order.
start = sum((vec(x,x,y,y,0) for x,y in product(range(2),repeat=2)), zeros(32,1))/2
J = K(id2,Z,eye(4),Y)
check(J**2, eye(32))
def C(s):
    return s[0]*eye(32)-I*s[1]*J


grid = [(cs0,cs0),(cs2,cs0),(cs3,cs0),(cs3,cs1),(cs3,cs2),(cs2,cs2),(cs0,cs2)]
for ca, sa in [cs0, cs1, cs2]:
    H = eye(4)-2*outer(ca*vec(1,0)-sa*vec(0,1))
    assert H.trace()==2
    check(H**2, eye(4))
    F = K(id2,H,eye(4))
    V = -I*F
    if sa == 0:
        check(V*J*V.H, J)
    if ca == sa:
        check(H, swap)
        check(V*J*V.H, K(eye(4),Z,id2,Y))
    check(V.H*(V*C(cs2)*V.H)*V, C(cs2))
    paths = []
    for t,s in grid:
        state = ((t[0]*eye(32)-I*t[1]*F)*C(s)*start).applyfunc(expand)
        check(state.H*state, eye(1))
        check(reduce_to(state, [2]*5,[1,2]), eye(4)/4)
        rr = [Matrix([s[0], (-1)**x*s[1]]) for x in [0,1]]
        pred = diag(*(K(id2,outer(r))/4 for r in rr))
        check(reduce_to(state,[2]*5,[0,3,4]), pred)
        m0,m1 = branch_pair(state,[2]*5,0,2)
        check(m0-m1, Z*t[1]**2*(2*ca*sa)**2)
        paths.append(state)
    check(paths[0], start)
    check(paths[-1], C(cs2)*start)
    assert rr[0].dot(rr[1]) == 0
    def dot(x,y):
        return x[0]*y[0]+x[1]*y[1]
    for (i,(t,s)),(j,(u,v)) in product(enumerate(grid),repeat=2):
        predicted = dot(s,v)*(dot(t,u)-I*(t[0]*u[1]-t[1]*u[0])/2)
        assert simplify(paths[i].dot(paths[j],hermitian=True)-predicted)==0
    print("write: peak success", (1+(2*ca*sa)**2)*Q(1,2), "7 states, 49 complex overlaps, same marginals and net map")
print("PASS. Symbolic and finite controls only. No occurrence inferred.")
