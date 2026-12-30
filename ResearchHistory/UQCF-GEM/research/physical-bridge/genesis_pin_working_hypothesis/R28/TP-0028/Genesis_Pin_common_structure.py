"""Genesis Pin • Common structure • 22 December 2026
Standalone numerical and exact checks. Run with Python 3.10+ and NumPy.
Use python3 Genesis_Pin_common_structure.py with assertions on. No network.
Numerical tests support the accompanying proofs. No physical measurements.

Source fixture and model references from Genesis_Pin_two_inputs.py.
WetLabEngine 728d6aabd37a9768fd86a9e9d2c706f96b7740ac, upstream.py
WetLabEngine 05471829b58bfe1c4794b1965e9b5f8524c1c23a, R28 ref 252
WetLabEngine 0f0828337259e79e0f2366a00d998288ec01da0a, R28 ref 253
"""
from itertools import combinations
from math import comb
from collections import Counter
from fractions import Fraction as Rat
import numpy as np

if not __debug__:
    raise RuntimeError('Enable assertions. Do not use -O.')
rng = np.random.default_rng(22122026)
eig, kron, rt, eye = np.linalg.eigvalsh, np.kron, np.sqrt, np.eye
a, b = 9/14, 5/14
z, x, u = eye(3)
n = (z+x+u)/rt(3)
cmax = rt(a*b)
eplus = np.array([rt(a), rt(b)])
eminus = np.array([rt(a), -rt(b)])
basis = np.stack([eplus, eminus], axis=1)
cs = [-rt(12)/14, -6/14]
I = eye(3)
tol = 2e-10
residuals = []


def adj(A):
    return A.conj().T


def pure(v):
    return np.outer(v, v.conj())


def B(c):
    return np.array([[a, c], [np.conj(c), b]])


def check(X, Y, label):
    diff = np.max(np.abs(np.asarray(X)-np.asarray(Y)))
    assert diff < tol, (label, diff)
    residuals.append(float(diff))


def support(A):
    val, vec = np.linalg.eigh(A)
    assert val[0] > -tol
    occ = val > tol
    return vec[:, occ], val[occ]


def root(A, power=0.5):
    vec, val = support(A)
    return (vec * val**power) @ adj(vec)


def check_iso(W):
    A = W.reshape(-1, 2)
    check(adj(A) @ A, eye(2), "isometry")


def families(W, D):
    # W[r,p,o,i]. M is the complete R+O output, Q is the P+O output.
    M = np.einsum('rpoi,ij,spqj->rosq', W, D, W.conj(), optimize=True)
    Q = np.einsum('rpoi,ij,rtqj->potq', W, D, W.conj(), optimize=True)
    return M.reshape(27, 27), Q.reshape(3*W.shape[1], -1)


def reduced(M):
    A = M.reshape(-1, 3, M.shape[0]//3, 3)
    return np.einsum('roto->rt', A), np.einsum('rort->ot', A)


def pmap(V, W):
    return np.einsum('ip,rpoj->rioj', V, W)


def joint_weight(Q):
    F = np.array([[0,0,0],[0,1/4,-1/6],[0,-1/6,5/9]])
    check(n @ F @ n, 17/108, "old effect")
    return float(np.trace(kron(pure(z), F) @ Q).real)


O = a*pure(n)+b*pure(z)
A = np.stack([kron(x,n),kron(u,z)], axis=1)
floor = (7-rt(19))/336
check(support(O)[1][0]/24, floor, "small old eigenvalue")


def source():
    # A 9-dimensional record basis for N(X) = 7X/8 + tr(X)I/24.
    K = root(eye(9)/24 + 7*pure(I.ravel())/8).T.reshape(9, 3, 3)
    for i in range(3):
        for j in range(3):
            D = np.outer(I[i], I[j])
            got = sum(k @ D @ adj(k) for k in K)
            check(got, 7*D/8+np.trace(D)*I/24, "channel basis")
    W = np.einsum('rpi,ioj->rpoj', K, A.reshape(3,3,2))
    check_iso(W)
    return W


def different_extension(W, larger=False, phase=-1):
    # Identity on psi+, phase on v (or mapping v to a new direction)
    # on psi-. Cross Gram element is unchanged for this choice of v.
    v = (rt(101)*x+rt(193)*u)/rt(294)
    Vp = eye(4,3) if larger else I
    Vm = Vp @ (I-pure(v))+np.outer(eye(4)[3],v) if larger else I+(phase-1)*pure(v)
    check(adj(Vm) @ Vm, I, "pointer isometry")
    plus = pmap(Vp,W) @ eplus
    minus = pmap(Vm,W) @ eminus
    alt = np.stack([plus,minus],axis=-1) @ np.linalg.inv(basis)
    check_iso(alt)
    old = reduced(families(alt,pure(eye(2)[0]))[0])[1]
    assert np.linalg.norm(old-pure(n)) > 0.01
    if not larger and phase == -1:
        check(old,(1-115/336)*pure(n)+(115/336)*pure(z),"strictly weaker data")
    if phase == 1j:
        d = pure(np.array([rt(a),-1j*rt(b)]))
        Q = families(alt,d)[1]
        f = kron(v,(x+u)/rt(2))
        check(Q @ f, np.zeros(9), "outside-line pure defect")
    return alt, Vp, Vm


def one_input_counterexample(W, i):
    """Construct a different isometry per raw input. Match the entire
    record + old state on that input but give its named joint effect zero.
    U acts on a purification for the proof, not as a physical operation.
    """
    D = B(cs[i])
    det_num = [33,9][i]
    det = Rat(det_num,196)
    lower = (23-det/Rat(5,14))/24
    assert lower == Rat([1577,1601][i],1680)
    assert (lower-Rat(1,2))**2 > Rat(1,4)-det
    check(np.linalg.det(D), float(det), "mixed determinant")
    # Rows f,g purify D. f is parallel to the first reference basis vector.
    L = np.linalg.cholesky(D)
    psi = np.einsum('rpoi,ie->pero', W,L).reshape(6,27)
    PE = psi @ adj(psi)
    # u_perp x f_perp is spanned by |z,1> and |x,1>.
    sub, comp = [1,3],[0,2,4,5]
    h = float(det)/(24*a)
    check(PE[np.ix_(sub,sub)], h*eye(2),"scalar compression")
    vals,V = np.linalg.eigh(PE[np.ix_(comp,comp)])
    m = vals[::-1]
    V = V[:,::-1]
    assert h+sum(m[:2]) >= float(lower)-tol
    lam, R = np.linalg.eigh(D)
    lam, R = lam[::-1], R[:,::-1]
    cos2 = (2*lam[0]-1)/(m[0]+m[1]-m[2]-m[3])
    assert 0 < cos2 < 1
    co, si = rt((1+cos2)/2),rt((1-cos2)/2)
    # Complement row order x0,x1,u0,u1. Each of the two rotations
    # mixes *different* pointer labels, so the reference stays diagonal.
    T = np.array([[co,0,0,-si],[0,si,co,0],[0,co,-si,0],[si,0,0,co]])
    U = np.zeros((6,6))
    U[np.ix_([0,1],sub)] = eye(2)
    U[np.ix_([2,3,4,5],comp)] = T @ adj(V)
    check(U @ adj(U),eye(6),"purification unitary")
    reshaped = (U @ psi).reshape(3,2,9,3).transpose(2,0,3,1)
    C = reshaped.reshape(-1,2)
    check(adj(C) @ C,np.diag(lam),"new reference spectrum")
    other = (C @ np.diag(1/rt(lam)) @ adj(R)).reshape(W.shape)
    check_iso(other)
    M0,Q0 = families(W,D)
    M,Q = families(other,D)
    check(M, M0, "one full mixed RO kept")
    check(joint_weight(Q0),17/4032,"stock weight")
    check(joint_weight(Q),0,"silent matched alternative")
    p,old = reduced(Q)
    assert len(support(p)[1]) == 3 and len(support(old)[1]) == 2
    assert np.trace(p @ pure(z)) > 0.001
    check(old,O,"old support stays")
    D2 = B(cs[1-i])
    mismatch = np.linalg.norm(families(other,D2)[0]-families(W,D2)[0])
    assert mismatch > 1e-3
    print(f"One record only • B{i}, J {joint_weight(Q0):.8f} to {joint_weight(Q):.2g}, "
          f"other RO mismatch {mismatch:.6g}")
    return other


def partition_control(W, return_unitary=False):
    """Refactor the source's visible 27-space, keeping O and P on the input line.

    Input W has indices (R, P, O, input) in the z,x,u convention, with
    dimensions (9,3,3,2). Return the new isometry in these coordinates.
    If requested, also return the common 27 x 27 visible unitary U such
    that M_new(B) = U M(B) U* for every B. This changes the tensor
    partition when viewed passively. It need not preserve a fixed R or O
    algebra on the 27-space, or the R marginals.

    Each pointer label p gets a fixed unit old tag d_p, with d_z = z.
    On the input line the pointer populations are (1, 29/2, 17/2)/24.
    The Gram of the six original visible vectors is unchanged.
    """
    W = np.asarray(W)
    if W.shape != (9, 3, 3, 2):
        raise ValueError("Expected the source W with shape (9,3,3,2).")
    z, x, u = np.eye(3)
    y = (x + u) / np.sqrt(2)
    n = (z + x + u) / np.sqrt(3)
    sigma = (9 * np.outer(n, n) + 5 * np.outer(z, z)) / 14
    C = 24 * sigma - np.outer(z, z)
    S = np.column_stack((z, y))
    lam, basis = np.linalg.eigh(S.T @ C @ S)
    # Rotate the columns of a square-root factor to norms sqrt(29/2),
    # sqrt(17/2). Their squared normalized inner product is 8893/24157.
    a = (29 / 2 - lam[0]) / (lam[1] - lam[0])
    c, s = np.sqrt(a), np.sqrt(1 - a)
    D = (S @ basis * np.sqrt(lam)) @ np.array([[s, -c], [c, s]])
    tags = np.column_stack((z, D / np.sqrt([29 / 2, 17 / 2])))
    # Columns are ordered z0,z1,x0,x1,u0,u1. The only nonzero
    # off-diagonal entries couple x0 and u1. Divide these by the tag
    # overlap so the new visible vectors have exactly the old Gram.
    V = W.transpose(0, 2, 1, 3).reshape(27, 6)
    G = V.conj().T @ V
    H = np.diag(np.diag(G))
    H[2, 5] = G[2, 5] / (tags[:, 1] @ tags[:, 2])
    H[5, 2] = H[2, 5].conjugate()
    # Positive definite since 8893/24157 > (21/(22 sqrt(3)))^2.
    r = np.zeros((9, 6), dtype=H.dtype)
    r[:6] = np.linalg.cholesky(H).conj().T
    alternative = np.einsum('rpi,op->rpoi', r.reshape(9, 3, 2), tags)
    V2 = alternative.transpose(0, 2, 1, 3).reshape(27, 6)
    if not np.allclose(V2.conj().T @ V2, G, atol=1e-12, rtol=1e-12):
        raise ValueError("W has a different visible Gram from the source.")
    if not return_unitary:
        return alternative
    # V = Q[:, :6] @ R[:6]. V2 @ inv(R[:6]) is another isometric frame.
    Q, R = np.linalg.qr(V, mode='complete')
    Q2, _ = np.linalg.qr(V2, mode='complete')
    Q2[:, :6] = np.linalg.solve(R[:6].T, V2.T).T
    return alternative, Q2 @ Q.conj().T


def verify_partition_control(W):
    """Numerically check the source and alternative. No imports of prior files."""
    alt, U = partition_control(W, return_unitary=True)

    def same(a, b):
        np.testing.assert_allclose(a, b, rtol=0, atol=2e-12)

    def rank(X):
        return int(np.count_nonzero(np.linalg.eigvalsh(X) > 1e-11))

    def marginals(T, D):
        M = np.einsum('rpoi,ij,spqj->rosq', T, D, T.conj()).reshape(27, 27)
        J = np.einsum('rpoi,ij,rtqj->potq', T, D, T.conj()).reshape(9, 9)
        R = np.einsum('roto->rt', M.reshape(9, 3, 9, 3))
        P = np.einsum('poto->pt', J.reshape(3, 3, 3, 3))
        O = np.einsum('rort->ot', M.reshape(9, 3, 9, 3))
        return M, J, R, P, O

    same(U.conj().T @ U, np.eye(27))
    v = W.transpose(0, 2, 1, 3).reshape(27, 6)
    w = alt.transpose(0, 2, 1, 3).reshape(27, 6)
    same(w.conj().T @ w, v.conj().T @ v)
    same(U @ v, w)
    T = alt.reshape(-1, 2)
    same(T.conj().T @ T, np.eye(2))
    # Channel identity up to the same U, and identical pointer channel,
    # verified on all four matrix units, including off-diagonal inputs.
    for D in np.eye(4).reshape(4, 2, 2):
        M, _, _, P, _ = marginals(W, D)
        M2, _, _, P2, _ = marginals(alt, D)
        same(U @ M @ U.conj().T, M2)
        same(P, P2)
    F = np.array([[0,0,0], [0,1/4,-1/6], [0,-1/6,5/9]])
    effect = np.kron(np.diag([1, 0, 0]), F)
    for i, c in enumerate((-np.sqrt(12), -6, np.sqrt(45), -np.sqrt(45))):
        D = np.array([[9, c], [c, 5]]) / 14
        M, J, R, P, O = marginals(W, D)
        M2, J2, R2, P2, O2 = marginals(alt, D)
        same(U @ M @ U.conj().T, M2)
        same(np.linalg.eigvalsh(M), np.linalg.eigvalsh(M2))
        same(P, P2)
        same(O, O2)
        same(np.trace(effect @ J), 17 / 4032)
        same(effect @ J2, np.zeros((9, 9)))
        same((rank(P), rank(O), rank(R), rank(J)), (3, 2, 6, 6))
        same((rank(P2), rank(O2), rank(R2), rank(J2)), (3, 2, 6 if i < 2 else 3, 3))
        same((rank(M), rank(M2)), (6, 6) if i < 2 else (3, 3))
    print("Visible unitary and Gram verified. P, O preserved on the line. "
          "PO rank 6 to 3, endpoint R rank 6 to 3, named weight 17/4032 to 0.")


def rank(X):
    return len(support(X)[1])


def proj(X):
    frame, _ = support(X)
    return frame @ adj(frame)


def delta3(T):
    # Six times the sum of triple products of distinct eigenvalues.
    return float((1-3*np.trace(T@T)+2*np.trace(T@T@T)).real)


def tr(X):
    return float(np.trace(X).real)


def analyze(M0,M1):
    """Only the anonymous pair as input. No tensor dimensions, reference
    qubit, channel, endpoint weights or receiver coordinates are used."""
    D = M1-M0
    U, e = support(M0+M1)
    Z = U/rt(e)
    P = U@adj(U)
    assert rank(M0)==rank(M1)==len(e)
    check([tr(M0),tr(M1)], [1,1], "unit traces")
    # Along M(s)=M0+sD, whiten M0+M1 to I and diagonalize M1.
    # Eigenvalues are 1-r + s(2r-1). Intersect their half-lines.
    r = eig(adj(Z)@M1@Z)
    left = max((v-1)/(2*v-1) for v in r if v>0.5+tol)
    right = min((v-1)/(2*v-1) for v in r if v<0.5-tol)
    assert left < 0 < 1 < right
    A0,A1 = M0+left*D, M0+right*D
    q = np.array([(s-left)/(right-left) for s in [0,1]])
    PA,PB = proj(A0),proj(A1)
    assert rank(A0)+rank(A1)==len(e)
    # Maximal tests on joint support annihilating the opposite endpoint.
    EA,EB = P-PB, P-PA
    for E,X,Y in [(EA,A0,A1),(EB,A1,A0)]:
        check(E@E,E,"projector")
        check(E@Y,0,"opposite endpoint absent")
        u = support(X)[0]
        assert min(eig(adj(u)@E@u))>0
    readings = np.array([[tr(E@M) for E in (EA,EB)] for M in (M0,M1)])
    ratios = np.array([(1-q[1])/(1-q[0]),q[1]/q[0]])
    check(readings[1]/readings[0],ratios,"two ratios")
    check(eig(root(M0,-0.5)@M1@root(M0,-0.5))[-len(e):][[0,-1]],ratios,"sharp")
    # Find minimal shared invariant subspaces by a graph on eigenlines.
    v, L = np.linalg.eigh(adj(U)@D@U)
    assert min(np.diff(v))>tol
    frame = U@L
    entries = abs(adj(frame) @ M0 @ frame)
    groups=[]
    left_set=set(range(len(v)))
    while left_set:
        comp={min(left_set)}
        while True:
            nxt=comp|set(np.flatnonzero(entries[list(comp)].max(axis=0)>tol))
            if nxt==comp:
                break
            comp=nxt
        left_set-=comp
        groups.append(sorted(comp))
    groups.sort(key=len)
    assert len(groups)==2 and len(groups[0])<len(groups[1])
    J=frame[:,groups[0]]
    E=J@adj(J)
    check(E@M0,M0@E,"reduces first")
    check(E@M1,M1@E,"reduces second")
    probs=[tr(E@M) for M in (M0,M1)]
    check(probs[0],probs[1],"fixed weight")
    pair=[adj(J)@M@J/p for M,p in zip((M0,M1),probs)]
    # Reconstruct the two small matrices up to a common basis and phases.
    diff=pair[1]-pair[0]
    alpha=-tr(pair[0]@diff)/tr(diff@diff)
    center=pair[0]+alpha*diff
    _,U0=np.linalg.eigh(center)
    U0=U0[:,::-1]
    off=(adj(U0)@pair[0]@U0)[0,1]
    assert abs(off)>tol
    U0[:,1]*=-np.conj(off)/abs(off)
    small=[adj(U0)@X@U0 for X in pair]
    return dict(A=A0,B=A1,EA=EA,EB=EB,q=q,lo=left,hi=right,ratios=ratios,
                readings=readings,sizes=list(map(len,groups)),small=small,
                E=E,mass=probs[0],line=J@U0,eig=v)


def intrinsic_checks(Ms):
    R=analyze(*Ms)
    print("Line endpoints at",R['lo'],R['hi'],"• ranks",rank(R['A']),rank(R['B']))
    print("Readings (rows are inputs)\n",R['readings'])
    print("Ratios",R['ratios'],"• block sizes",R['sizes'],"• fixed mass",R['mass'])
    assert R['sizes']==[2,4]
    check(R['mass'],1/24,"derived mass")
    check(R['small'],[B(c) for c in cs],"recovered raw geometry")
    check(R['q'],[(1-c/cmax)/2 for c in cs],"affine fractions")
    d=cs[0]-cs[1]
    gs = [22-7*rt(3),22+7*rt(3)]
    positive = d/24*np.array([1,*rt(gs)])
    check(R['eig'],np.r_[-positive[::-1],positive],"change spectrum")
    # Exact positivity test in the complementary block for the raw
    # difference score. The lower bound is attained on the small block.
    p,q=Rat(9,14),Rat(5,14)
    determinant = (21**2)*4*(p*q)**2-147*(1-2*p*q)**2
    assert determinant==Rat(4899,98)>0
    D=Ms[1]-Ms[0]
    for s,X in [(-1,R['A']),(1,R['B'])]:
        V=support(X)[0]
        check(eig(adj(V)@(s*D)@V)[0],2*cmax*d/24,"endpoint sign and bound")
        # A general positive sub-contribution of the endpoint.
        for _ in range(16):
            Y=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
            L=root(X) @ V @ Y
            Z=L @ adj(L) / tr(Y @ adj(Y))
            assert min(eig(X-Z))>-tol
            assert tr(s*D@Z)>=2*cmax*d/24*tr(Z)-tol
    # Declare NO hidden decomposition. Check invariance to arbitrary
    # common coordinate changes and removal of all unoccupied dimensions.
    for dim in (6,27):
        C=support(Ms[0]+Ms[1])[0] if dim==6 else eye(27)
        for _ in range(5):
            V=np.linalg.qr(rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)))[0]
            T=V@adj(C)
            r=analyze(*[T@M@adj(T) for M in Ms])
            for k in ('E','EA','EB','A','B'):
                check(r[k],T@R[k]@adj(T),"unitary covariance")
            check(r['small'],R['small'],"basis free")
    # Without consistency at the boundaries a common interior summand exists.
    T=proj(sum(Ms))*min(support(M)[1][0] for M in Ms)/2
    assert min(eig(Ms[0]-T))>-tol and min(eig(Ms[1]-T))>-tol
    assert min(eig(R['A']-T)) < -1e-4
    # Three non-collinear levels in a classical example give intersecting
    # endpoint supports. The middle outcome can be an unchanged contribution.
    X0=np.diag([1/2,1/3,1/6])
    X1=np.diag([1/6,1/3,1/2])
    mid=np.diag([0,1/3,0])
    for k in [-0.5,1.5]:
        A0=X0+k*(X1-X0)
        assert rank(A0)==2 and min(eig(A0-mid))>-tol
    print("Matched small blocks, score, ratios and 10 anonymous basis changes.")
    return R


def full(W,D):
    T=W.transpose(0,2,1,3).reshape(-1,2)
    return T@D@adj(T)


def hidden(T,Y):
    return np.einsum('rpsq,qp->rs',T.reshape(27,3,27,3),Y)


def test_extensions(W,R):
    d=cs[0]-cs[1]
    maps = [W,pmap(I[[1,0,2]],W),different_extension(W)[0],
            different_extension(W,False,1j)[0]]
    D=families(W,B(cs[1]))[0]-families(W,B(cs[0]))[0]
    for i,T in enumerate(maps):
        G=[full(T,B(c)) for c in cs]
        H=sum(G)/2
        check(delta3(H),0,"third moment")
        assert rank(H)==2
        check(tr(G[0]@G[0]),65/98,"single purity")
        for k,X in [('A',G[0]+R['lo']*(G[1]-G[0])),('B',G[0]+R['hi']*(G[1]-G[0]))]:
            assert rank(X)==1
            check(hidden(X,I),R[k],"lift endpoint")
        for j in range(25):
            y=z if j==0 else rng.normal(size=3)+1j*rng.normal(size=3)
            Y=pure(y/np.linalg.norm(y))
            X=[hidden(g,Y) for g in G]
            r=np.array([[tr(E@Z) for E in (R["EA"],R["EB"])] for Z in X])
            assert np.min(r)>1e-7
            check(r[1]/r[0],R['ratios'],"all hidden directions")
            score=tr(D@(X[1]-X[0]))
            assert score>=d*d/288-tol
            if i==0 and j==0:
                check(score,d*d/288,"sharp score")
    print("100 hidden directions across four compatible maps passed.")
    C=[one_input_counterexample(W,i) for i in [0,1]]
    g=[full(T,B(c)) for T,c in zip(C,cs)]
    M=sum(g)/2
    for T,c in zip(C,cs):
        check(families(T,B(c))[0],families(W,B(c))[0],"individual matches")
    assert delta3(M)>1e-4
    print("Independent silent realizations violate the common support test.",
          "Mixture rank",rank(M),"• third-moment residual",delta3(M))


def quantum():
    W=source()
    R=intrinsic_checks([families(W,B(c))[0] for c in cs])
    test_extensions(W,R)
    verify_partition_control(W)
    alt,U=partition_control(W,True)
    Q=analyze(*[families(alt,B(c))[0] for c in cs])
    check(Q['ratios'],R['ratios'],"refactorization ratios")
    check(Q['E'],U@R['E']@adj(U),"refactorization block")
    assert Rat(8893,24157)>Rat(21**2,22**2*3)
    print(f"{len(residuals)} tolerance checks • maximum absolute residual {max(residuals):.4g}")


# Recover incidence using only an anonymous undirected graph.

# Run with Python 3.10+ and NumPy. All checks are integer computations.
# The two fixtures reproduce finite() in Genesis_Pin_two_inputs.py.
# The graph reconstruction never consults the fixture labels or positions.

# Uniqueness, conditional on an injective representation by subsets of
# 12 points of size at most four with distance-eight adjacency:
# An edge forces both endpoints to be disjoint four-sets. If two active
# vertices overlap in t points, their codegree is at most C(4+t,4).
# Thus codegree >15 forces overlap three and >5 forces overlap at least two.

# A clique of k-sets sharing k-1 points pairwise lies in a star through a
# fixed (k-1)-set or inside one (k+1)-set. Indeed, for two members S+a and
# S+b, another must contain S or lie in S+{a,b}. In the second case if it
# omits an element of S, no S+c with c outside that union can join it.
# Hence a clique of size >k+1 forces a star. The 220 large cliques found
# for k=4 must use distinct triples: two intersect in at most one vertex
# (checked below), so their union has size >=11, exceeding a star's 9.
# Each active vertex occurs four times, exhausting its four triples.

# If every cross-codegree exceeds 5, the underlying triples must share two
# points. Otherwise choose an extension of each avoiding the other triple
# and the first extra point, possible with >=6 choices each. The resulting
# four-sets would overlap in at most one point. This one-sided implication
# and the 2970 edges force the whole J(12,3) graph, by counting. Its large
# cliques are all pair stars, and intersecting pair stars give J(12,2).
# The latter's large cliques are precisely the point stars. This forces
# all active incidences up to relabeling. No fourth point can be present
# on an isolate: only 24 four-sets are absent, fewer than the 70 disjoint
# from any four-set. The graph alone does not assign supports to isolates.



def fixture(idx):
    reserved = {sum(1 << (base+(j+i)%6) for i in range(4))
                for base in (0,6) for j in range(6)}
    low = [sum(1<<i for i in s) for s in combinations(range(12),4)]
    low = [r for r in low if r not in reserved]
    gains = [(0,4,4),(36,0,8),(38,8,0),(42,0,0),(50,2,2),(151,8,0),
             (153,0,8),(271,8,10),(278,10,8),(474,10,8),(478,6,6),(479,8,10)]
    for row in gains:
        bit = 1 << row[idx]
        assert low[row[0]] & bit
        low[row[0]] ^= bit
    assert len(low) == len(set(low)) == 483
    return low


def graph(low):
    return np.array([[(x ^ y).bit_count() == 8 for y in low] for x in low],
                    dtype=np.int64)


def stars(adj, expected, threshold):
    """Enumerate all maximal cliques by pivoted Bron-Kerbosch."""
    neighbors = [set(np.flatnonzero(row).tolist()) for row in adj]

    def visit(group, pool, done):
        if not (pool or done):
            yield group
            return
        pivot = max(pool | done, key=lambda u: len(pool & neighbors[u]))
        for v in pool - neighbors[pivot]:
            yield from visit(group + [v], pool & neighbors[v], done & neighbors[v])
            pool.remove(v)
            done.add(v)

    cliques = list(visit([], set(range(len(adj))), set()))
    counts = Counter(map(len, cliques))
    assert counts == expected
    print(f"{len(adj)} vertices, {int(adj.sum())//2} edges, "
          f"maximal cliques by size {dict(sorted(counts.items()))}")
    return [set(s) for s in cliques if len(s) >= threshold]


def recover(G):
    """Input is the adjacency matrix only. Output columns are anonymous."""
    assert G.shape == (483, 483) and np.array_equal(G, G.T)
    assert not G.diagonal().any() and np.all((G == 0) | (G == 1))
    G = G.astype(np.int64)
    active = np.flatnonzero(G.any(axis=1))
    A = G[np.ix_(active, active)]
    assert len(active) == 471 and A.sum() == 2*15741
    C = A @ A
    assert Counter(C[A.astype(bool)].tolist()) == {0: 2*651, 1: 2*15090}
    assert (C*A).sum() == 6*5030
    print("471 active, 12 isolated, 15741 edges, 651 without a triangle, "
          "15090 in one triangle, 5030 triangles")

    # Distinct diagonal entries of A^6 certify pointwise rigidity of the
    # active graph. The maximum degree is 70, and 70**6 fits in int64.
    assert max(A.sum(axis=1)) == 70
    walks = ((A @ C)**2).sum(axis=1)
    assert len(set(walks)) == len(active)
    print("471 distinct length-six closed-walk counts. Only isolates permute.")

    J4 = C > 15
    np.fill_diagonal(J4, False)
    assert J4.sum() == 2*7206
    triples = stars(J4, {3:18, 4:130, 5:637, 6:10, 7:24, 8:18, 9:168}, 6)
    assert len(triples) == comb(12, 3)
    assert all(len(s & t) <= 1 for s,t in combinations(triples, 2))
    assert Counter(i for s in triples for i in s) == {i:4 for i in range(471)}

    # The diagonal codegrees all exceed five and can be included.
    assert C.diagonal().min() > 5
    cross = np.stack([np.all(C[list(s)] > 5, axis=0) for s in triples])
    J3 = np.stack([np.all(cross[:, list(t)], axis=1) for t in triples])
    np.fill_diagonal(J3, False)
    assert J3.sum() == comb(12, 3)*3*9 == 2*2970
    pairs = stars(J3, {4:495, 10:66}, 5)
    J2 = np.array([[s != t and bool(s & t) for s in pairs] for t in pairs])
    assert J2.sum() == comb(12, 2)*2*10 == 2*660
    points = stars(J2, {3:220, 11:12}, 4)

    columns = [{v for p in pt for t in pairs[p] for v in triples[t]} for pt in points]
    columns.sort(key=lambda col: sorted(walks[i] for i in col))
    M = np.array([[int(v in col) for col in columns] for v in range(len(A))])
    assert np.all(M.sum(axis=1) == 4)
    assert Counter(M.sum(axis=0)) == {152:1,154:1,156:2,157:2,158:4,160:2}
    overlap = M @ M.T
    assert np.array_equal(overlap == 0, A)
    assert len(set(map(tuple, M))) == 471
    ranges = [(int(C[overlap == t].min()), int(C[overlap == t].max()))
              for t in range(4)]
    assert ranges == [(0,1), (1,5), (6,15), (24,35)]
    print("Codegree ranges by recovered overlap 0–3", ranges)
    print("Active column sizes", sorted(M.sum(axis=0).tolist()))
    return active, M


def finite_audit():
    low_a, low_b = fixture(1), fixture(2)
    G = graph(low_a)
    assert np.array_equal(G, graph(low_b))
    changed = {i for i in range(len(G)) if low_a[i] != low_b[i]}
    assert len(changed) == 8 and all(not G[i].any() for i in changed)
    order = np.random.default_rng(2026).permutation(len(G))
    active, M = recover(G[np.ix_(order, order)])
    # Only now compare the inferred columns with both original fixtures.
    for low in (low_a, low_b):
        source = [[(low[i] >> j) & 1 for i in order[active]] for j in range(12)]
        assert sorted(source) == sorted(M.T.tolist())
    print("Both fixtures match up to coordinate permutation. "
          "Eight isolated assignments differ on the identical graph.")


if __name__ == "__main__":
    quantum()
    finite_audit()
    print("All checks passed. The proofs give the exact claims.")
