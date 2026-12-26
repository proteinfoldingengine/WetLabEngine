"""Exact checks of four-pure-preparation mismatch reconstruction."""
from itertools import permutations
from sympy import Matrix, Rational as R, Poly, diag, eye, prod, simplify, sqrt, symbols

J = diag(1, 1, -1, -1)
lam = symbols("lambda")

def signed_edge(edge):
    G = eye(4)
    for i in range(4):
        for j in range(i+1, 4):
            G[i,j] = G[j,i] = R(-1 if (i,j) == edge else 1, 4)
    return G

def antisymmetric_weight(G):
    weight = 0
    for perm in permutations(range(4)):
        inversions = sum(perm[i] > perm[j] for i in range(4) for j in range(i+1, 4))
        weight += (-1)**inversions * prod(G[i,perm[i]] for i in range(4))
    return weight / 24

def moments(G):
    H = J*G
    s, k, D = (H**2).trace()/2, (H**3).trace()/3, G.det()
    p = H.charpoly(lam).as_expr()
    assert simplify(p - (lam**4-s*lam**2-k*lam+D)) == 0
    assert antisymmetric_weight(G) == D/24
    return s, k, D

def cross_block(C):
    return eye(2).row_join(C).col_join(C.T.row_join(eye(2)))

def check_root(G, T):
    s,k,D = moments(G)
    y = T*T
    assert simplify(y*((y-s)**2-4*D)-k*k) == 0
    assert simplify(y-s-2*sqrt(D)) >= 0

a,b = signed_edge((0,1)),signed_edge((0,2))
ma,mb = moments(a),moments(b)
assert ma[0] == mb[0] and ma[2] == mb[2]
assert abs(ma[1]) == R(1,8) and mb[1] == 0
assert all(abs(a[i,j]) == abs(b[i,j]) for i in range(4) for j in range(4))
assert all(G[:i,:i].det() > 0 for G in (a,b) for i in range(1,5))
for G in (a,b):
    polynomial = (J*G).charpoly(lam).as_expr()
    evs = Poly(polynomial, lam).all_roots()
    # Exact root-ordering control, with the squared sum reduced by the spectral factors.
    if G == b:
        T = sqrt(mb[0]+2*sqrt(mb[2]))
        check_root(G,T)
    else:
        assert len(evs) == 4 and sum(1 for e in evs if e > 0) == 2

C1=Matrix([[1,1],[1,1]])/3
C2=Matrix([[1,1],[1,-1]])/3
G1,G2=cross_block(C1),cross_block(C2)
m1,m2=moments(G1),moments(G2)
assert m1[:2] == m2[:2] and m1[2] != m2[2]
check_root(G1,1+sqrt(5)/3)
check_root(G2,2*sqrt(7)/3)

check_root(cross_block(eye(2)),0)
check_root(eye(4),2)
rank3 = cross_block(diag(1, R(1,2)))
assert rank3.rank() == 3
check_root(rank3,sqrt(3)/2)
for G in (a,b,G1,G2):
    s,k,D=moments(G)
    p=[2,3,0,1]
    assert moments(G.extract(p,p)) == (s,-k,D)
print("Same six fidelities and determinant, |k| differs: 1/8 versus 0")
print("Same six fidelities and k=0, determinants differ; orthonormal endpoints recovered")
print("Antisymmetric probabilities, sign relabeling, zero and rank-three boundaries exact")
