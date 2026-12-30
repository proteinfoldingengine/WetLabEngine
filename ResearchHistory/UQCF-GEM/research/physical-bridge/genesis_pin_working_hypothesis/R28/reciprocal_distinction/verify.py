"""Exact checks for reciprocal distinction. Run with Python 3 and SymPy."""
from itertools import permutations
from sympy import (I, Matrix, Rational as R, diag, eye, kronecker_product as tensor,
                   ones, re, sign, simplify as s, sqrt, trace as tr, zeros)
if not __debug__:
    raise RuntimeError("Assertions required")


def ray(v):
    x = Matrix(v)
    return x*x.H/(x.H*x)[0]


def comm(x, y):
    return x*y-y*x


def check(x, y):
    z = x-y
    if hasattr(z, 'rows'):
        assert z.applyfunc(s) == zeros(z.rows, z.cols), z
    else:
        assert s(z) == 0, z


def minimum(states, w):
    # First variation certifies a global minimum including inactive entries.
    check(sum(w), 1)
    assert len(w) == len(states) and min(w) >= 0
    M = sum((x*rho for x,rho in zip(w, states)), zeros(states[0].rows))
    p = s(tr(M*M))
    for rho,x in zip(states,w):
        a = s(tr(rho*M))
        assert a >= p and (x == 0 or a == p)
    return M, p, s(tr(M**3)-p*p)


def pure(states, w, triple=True):
    n = len(states)
    M,p,V = minimum(states,w)
    v = [s(tr(x*M*M)-tr(x*M)**2) for x in states]
    check(sum(x*y for x,y in zip(w,v)),V)
    S,D = zeros(n),zeros(n)
    for i,x in enumerate(states):
        check(x*x,x)
        check(tr(x),1)
        C = comm(x,M)
        B = comm(x,C)
        check(tr(C.H*C),2*v[i])
        check(B**3,v[i]*B)
        for j,y in enumerate(states):
            S[i,j] = s(tr(y*B))
            check(S[i,j],tr(C.H*comm(x,y)))
            if triple:
                check(S[i,j],2*sum(t*(re(tr(z*x*y))-tr(z*x)*tr(x*y))
                                    for z,t in zip(states,w)))
            D[i,j] = s(S[i,j]/sqrt(v[i])) if v[i] else 0
        check(S[i,i],0)
        check(sum(w[j]*S[i,j] for j in range(n)),2*v[i])
    active = [i for i in range(n) if w[i]]
    for i in range(n):
        if v[i]:
            j = max((k for k in active if k != i),key=lambda k:S[i,k])
            assert S[j,i] >= S[i,j] >= 2*v[i]/(1-w[i]) > 0
            assert 0 < tr(states[i]*states[j]) < 1
    for i in active:
        for j in active:
            check(S[i,j],S[j,i])
    if V:
        m = len(active)
        pairs = [(i,j) for i in active for j in active if S[i,j]>0]
        assert max(S[i,j] for i,j in pairs) >= 2*V/(1-sum(x*x for x in w))
        assert max(D[i,j]*D[j,i] for i,j in pairs) >= R(2*m,m-1)**2*V
    return M,V,S,D


def spectral_sign(B):
    # Compute each orthogonal spectral projector including degenerate eigenspaces.
    result = zeros(B.rows)
    for eigenvalue,_,vectors in B.eigenvects():
        if eigenvalue:
            U = Matrix.hstack(*vectors)
            result += sign(eigenvalue)*U*(U.H*U).inv()*U.H
    return result.applyfunc(s)


def direct(states,w):
    M,p,V = minimum(states,w)
    rows = []
    for x in states:
        F = spectral_sign(comm(x,comm(x,M)))
        rows.append([s(tr(y*F)) for y in states])
    return Matrix(rows),V


def run():
    H = [ray(v) for v in ([0,1,1],[1,0,1],[1,1,0])]
    L = [ray(v) for v in ([1,0,0],[-1,sqrt(3),0],[-1,-sqrt(3),0])]
    w = [R(1,3)]*3
    M,V,S,D = pure(H,w)
    check(V,R(1,18))
    check(S,(ones(3)-eye(3))/6)
    check(D,(ones(3)-eye(3))/sqrt(2))
    check(direct(H,w)[0],D)
    check(pure(L,w)[3],zeros(3))
    for i,x in enumerate(H):
        F = spectral_sign(comm(x,comm(x,M)))
        for j,y in enumerate(H):
            check(tr(x*y),tr(L[i]*L[j]))
            check(tr(I*comm(x,M)*y),0)
            for t in (1,-1):
                Q = (F**2+t*F)/2
                check(Q*Q,Q)
                check(tr(Q),1)
                check(tr(y*Q),R(1,2) if i==j else R(3,8)+t/(2*sqrt(2)))
    print("L and H: same pair overlaps. L zero. H V=1/18, S=1/6, Delta=1/sqrt(2) off diagonal.")
    print("H: own 1/2,1/2. Other 3/8 +/- 1/(2 sqrt(2)), residual 1/4. First commutator silent.")
    inactive = ray([2,1,1])
    check(tr(inactive*M),R(11,18))
    A = H+[inactive]
    B = pure(A,w+[0])[2]
    assert any(B[j,3] > B[3,j] > 0 for j in range(3))
    check(pure(H+[H[0]],[R(1,6),*w[1:],R(1,6)])[3][:3,:3],D)
    U = diag(I,1,-I)
    for order in permutations(range(3)):
        idx = list(order)+[3]
        check(pure([U*A[k]*U.H for k in idx],w+[0])[2],B.extract(idx,idx))
    print("Inactive incompatible ray, repeated ray, six permutations and complex unitary passed.")
    T = [ray(v) for v in ([1,1],[1,I],[1,0])]
    _,vt,st,dt = pure(T,w)
    check(vt,R(1,18))
    check(st,S)
    for x,y,z in permutations(T):
        check(re(tr(z*x*y)),tr(x*z)*tr(x*y))
    print("Pauli +X,+Y,+Z: every all-distinct cubic residual zero. Reciprocal score positive.")
    G = Matrix([[1,R(1,2),R(1,2)],[R(1,2),1,R(3,4)],[R(1,2),R(3,4),1]])
    A = G.cholesky().T
    check(A.H*A,G)
    _,va,_,da = pure([ray(A[:,k]) for k in range(3)],[R(i,41) for i in (17,12,12)])
    check(va,R(4140,68921))
    check(da[0,1]**2,R(5,8))
    for i,j in permutations(range(3),2):
        check(min(da[i,j]**2,da[j,i]**2),R(15,29))
    assert R(15,29) < 9*va
    print("Asymmetric triple: each smaller squared gap 15/29 < 9V. Only the geometric mean has this floor.")
    for m in (2,3,4,5,7):
        for r in (R(1,2),R(1,5)):
            basis = eye(m+1)
            family = [ray(sqrt(r)*basis[:,0]+sqrt(1-r)*basis[:,i+1]) for i in range(m)]
            _,vm,sm,dm = pure(family,[R(1,m)]*m,False)
            lam = (1+(m-1)*r)/m
            check(vm,r*r*lam*(1-lam))
            check(sm,R(2*m,m-1)*vm*(ones(m)-eye(m)))
            check(dm,R(2*m,m-1)*sqrt(vm)*(ones(m)-eye(m)))
    print("Both bounds saturated for m=2,3,4,5,7 and common inner products 1/2,1/5.")
    tau = diag(R(3,4),R(1,4))
    Ht = [tensor(x,tau) for x in H]
    Lt = [tensor(x,tau) for x in L]
    Dh,Vh = direct(Ht,w)
    check(Dh,D)
    assert Vh != V
    Dl,Vl = direct(Lt,w)
    check(Dl,zeros(3))
    check(Vl,R(3,256))
    for x in Lt:
        check(comm(x,minimum(Lt,w)[0]),zeros(6))
    print("Mixed spectator: L V'=3/256 with complete silence. H Delta unchanged despite changed V.")
    def append_component(states):
        return [diag(x,0) for x in states]+[diag(zeros(states[0].rows),1)]
    old = append_component(H)
    new = append_component(Ht)
    # The common recovery pinches two blocks, then traces out tau in the first.
    for x,y in zip(old,new):
        partial = Matrix(3,3,lambda i,j:sum(y[2*i+t,2*j+t] for t in (0,1)))
        check(diag(partial,y[-1,-1]),x)
    d0 = direct(old,[R(2,9)]*3+[R(1,3)])[0]
    d1 = direct(new,[R(16,63)]*3+[R(5,21)])[0]
    check(d1,d0)
    check(d0,diag(D,0))
    print("Disconnected recovery: component mass 2/3 -> 16/21, full 4 by 4 Delta unchanged.")
    print("All exact checks passed.")


if __name__ == "__main__":
    run()
