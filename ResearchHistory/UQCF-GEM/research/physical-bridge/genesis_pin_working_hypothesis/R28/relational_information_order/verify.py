"""Deterministic exact controls for the tensor-free comparison. Run with assertions."""
from itertools import permutations
from sympy import Matrix, I, Rational as R, diag, eye, ones, zeros, sqrt, symbols, simplify, Poly

# Averaging over diagonal signs kills off-diagonals. All within-block swaps
# leave a two-dimensional diagonal solution space.
A = eye(8)
rows = Matrix.vstack(*[A[i, :] - A[j, :] for block in [range(2), range(2, 8)]
                       for i, j in permutations(block, 2)])
assert rows.rank() == 6
P = diag(1, 1, 0, 0, 0, 0, 0, 0)
Q = A - P
assert rows * P.diagonal().T == rows * Q.diagonal().T == zeros(rows.rows, 1)
delta = P / 2 - Q / 6
u = Matrix([1, 0, sqrt(3), 0, 0, 0, 0, 0])/2
L = u*u.H
assert (L*delta).trace() == 0
x, y = 4*P*L*P, R(4, 3)*Q*L*Q
def tv(parts):
    assert sum(parts, zeros(8)) == A
    assert all(m*m == m == m.H for m in parts)
    return sum(abs((m*delta).trace()) for m in parts)/2
assert [tv(c) for c in [[A], [y, A-y], [x, y, A-x-y], [x, y, P-x, Q-y]]] == [0,R(1,6),R(1,2),1]
assert x != A.elementary_row_op('n<->m', row1=0, row2=1)*x*A.elementary_col_op('n<->m', col1=0, col2=1)
print('Bare pair: block commutant dimension 2. Extra silent ray: 0 1/6 1/2 1.')

# Squared overlaps in the order h,a,y,b,z
W = eye(5)
for i,j in permutations(range(5), 2):
    W[i,j] = {(0,1):R(4,5), (0,2):R(1,2), (1,2):R(2,5),
              (3,4):R(1,9)}.get(tuple(sorted((i,j))),R(1,3))
scores = [R(89,30), R(43,15), R(77,30), R(19,9), R(19,9)]
assert list(W*ones(5,1)) == scores
def order(m):
    return {(i,j) for i,j in permutations(range(5),2)
            if all(m[i,k] <= m[j,k] for k in set(range(5))-{i,j})}
for perm in permutations(range(5)):
    m = W.extract(perm,perm)
    assert order(m) == {(i,j) for i,j in permutations(range(5),2)
                        if scores[perm[i]] <= scores[perm[j]]}
for i,j in order(W):
    if scores[i] < scores[j]:
        assert len({W[i,k]/W[j,k] for k in set(range(5))-{i,j}}) > 1
bad = W.copy()
bad[0,3] = bad[3,0] = R(1,4)
assert order(bad) != order(W)
assert len(order(ones(5)/3 + 2*eye(5)/3)) == 20
assert len(order(eye(5))) == 20
print('Third-ray order: all 120 labels, 9 strict pairs, 1 tie. No constant strict ratio.')

for sign, moment in [(1,R(4,15)),(-1,0)]:
    cols = [Matrix(a) for a in [[1,0,0],[2,1,0],[1,0,1],[1,I,I],[1,-I,sign*I]]]
    V = Matrix.hstack(*(v/v.norm() for v in cols))
    G, F = V.H*V, V*V.H
    assert (G.multiply_elementwise(G.conjugate())-W).applyfunc(simplify) == zeros(5)
    assert F.rank() == 3
    assert simplify((G**3)[3,3]-(G**3)[4,4]) == moment
    assert all(simplify((G**k)[3,3]-(G**k)[4,4]) == 0 for k in ([1,2,3] if sign==-1 else [1,2]))
    assert (V[:,3].conjugate() == V[:,4]) == (sign==-1)
    assert simplify((F**3).trace()) == (R(194,5) if sign==1 else R(184,5))
print('Moment test: b minus z = 4/15 and 0. Profile counts 5 and 4.')

mins = [(W-eye(5)/10)[:k,:k].det() for k in range(1,6)]
assert mins == [R(9,10),R(17,100),R(13,125),R(853,11250),R(2059,37500)]
t = symbols('t', real=True)
lower = lambda i: (scores[i]-5+t)/(2*t-5)
for i,gap in [(0,R(1,10)),(1,R(1,16))]:
    poly = Poly(simplify((lower(i)-scores[3]/t-gap)*t*(2*t-5)*720),t)
    assert poly.degree()==2 and poly.LC()>0 and poly.discriminant()<0
assert all(s>R(5,2) for s in scores[:3])
assert 1-scores[3]/scores[0] == R(77,267) > R(1,4)
assert lower(3).subs(t,3) == R(1,9)
assert simplify(lower(3).diff(t)*(2*t-5)**2)>0
assert lower(0).subs(t,3)==R(29,30)
assert simplify(lower(0).diff(t)*(2*t-5)**2)<0
assert 1/sqrt(3)-1/sqrt(30)>R(1,3)
assert sqrt(3)-sqrt(2)<R(1,3)
v = Matrix([1,1,0,3,3])
assert (v.T*W*v)[0]==R(158,5)
assert sum(v)-sqrt(2*(v.T*W*v)[0]) > R(1,20)
assert (1-sqrt(R(4,5)))/2>R(1,20)
assert 2*3*20+16 == 136 and R(1,20)/136==R(1,2720)
assert R(1,10)/8/4==R(1,320)
print('W-I/10 minors:', *mins)
print('Witness bounds verified. Cross pair: 1/16, 1/2720, positive final gap.')
