"""Exact moving-cut calculation. Python 3 with SymPy."""
import json
from itertools import product
from sympy import zeros, ones, eye, Matrix, Rational as R
if not __debug__:
    raise RuntimeError('Enable assertions')


def check(L):
    n = L*L
    B, C = zeros(n, 2*n), zeros(2*n, n)
    H = zeros(2*L, 2*n)

    def v(x, y):
        return (x % L)+L*(y % L)

    for x, y in product(range(L), repeat=2):
        p = v(x, y)
        B[p, 2*p] = B[p, 2*p+1] = -1
        B[v(x+1,y), 2*p] = B[v(x,y+1), 2*p+1] = 1
        C[2*p, p] = C[2*v(x+1,y)+1, p] = 1
        C[2*p+1, p] = C[2*v(x,y+1), p] = -1
        H[x,2*p] = H[L+y,2*p+1] = 1
    assert (B*C).is_zero_matrix and (H*C).is_zero_matrix
    U = Matrix(2*n, 2, lambda i,j: int(i%2 == j))
    assert U.T*U == n*eye(2) and (C.T*U).is_zero_matrix and (B*U).is_zero_matrix
    for a, k in product(range(2), range(L)):
        A = Matrix(1, n, lambda _,p: int(1 <= (int(p)%L if a==0 else int(p)//L) <= k))
        assert H[L*a+k,:] == H[L*a,:]-A*B
    # One vertex and one face equation are redundant.
    M = B[:-1,:].col_join(C.T[:-1,:])
    unit = eye(2*n)[:, :2]
    q = B*unit
    rhs = (-q[:-1,:]).col_join(zeros(n+1, 2))
    grad = -B.T[:, :-1]*(B[:-1,:]*B.T[:, :-1]).inv(method='DM')*q[:-1,:]
    assert U.T*grad == zeros(2,2)
    solves = []
    for k in range(L):
        K = H[[k, k+L],:]
        Tinv = M.col_join(K).inv(method='DM')
        j = Tinv*rhs
        assert B*j == -q and (C.T*j).is_zero_matrix and (K*j).is_zero_matrix
        offset = R(L-1,L) if k == 0 else -R(1,L)
        assert j-grad == U*offset/L
        assert (j-grad).T*(j-grad) == eye(2)*offset**2
        solves.append(j)
        moved = rhs.copy()
        moved[-2:,:] = -(K-H[[0,L],:])*unit
        assert Tinv*moved == solves[0]
    assert sum(solves, zeros(2*n, 2)) == L*grad
    assert (solves[0]-solves[1]).T*(solves[0]-solves[1]) == eye(2)
    assert (B*(-unit)+q).is_zero_matrix
    assert (ones(1,n)*C.T).is_zero_matrix
    assert sum(eye(n)[:,0]) == 1
    supported = [sum(int(v!=0) for v in grad[:,i]) for i in (0,1)]
    if L == 7:
        assert supported == [85,85]
        R0 = C.T.col_join(H[[0,L],:])
        assert (R0*C[:,0]).dot(R0*C[:,0]) == 20
    return dict(L=L, edges=2*n, cycle_dim=n+1, face_rank=n-1,
                supports=supported, cut_through=str(R(L-1,L)), cut_elsewhere=str(R(1,L)),
                distance_between=1, mean_equals_gradient=True, corrected_targets_match=True,
                horizontal_and_vertical=True, inconsistent_face_sum_rejected=True)


print(json.dumps([check(L) for L in (3,4,5,6,7,8,9)], indent=2))
