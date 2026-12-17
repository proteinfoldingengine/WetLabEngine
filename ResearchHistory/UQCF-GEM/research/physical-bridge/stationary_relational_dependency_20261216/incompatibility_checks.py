"""Independent linear tests of the one-state commutation conditions.
All matrices refer to the given finite family. No process is simulated.
"""
import os
for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np
from cross_checks import logical, norm1, root, g, k, maps, q, a, b, r

seed = 16122706
rng = np.random.default_rng(seed)
tol = 1e-10
I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
traceless = [X, Y, Z]
directions = np.array([np.kron(x, y)/2 for x in traceless for y in traceless])
pi = logical(a*b)
W = np.kron(Z,Z)
H = np.kron(Z,X)
order = [0, 3, 1, 2]
D = np.eye(4)[order]
errors = []


def require(test, message):
    if not test:
        raise AssertionError(message)


def check(x, y, label):
    err = np.max(np.abs(np.asarray(x)-y))
    require(np.isfinite(err) and err < tol, (label,err))
    errors.append(err)


def comm(x, y):
    return x@y-y@x


def validate(x):
    check(x.conj().T, x, "Hermitian")
    require(np.linalg.eigvalsh(x).min() >= -tol, "positivity")
    u = x.reshape(2,2,2,2)
    check(np.trace(u,axis1=1,axis2=3),np.diag([b,a]),"left")
    check(np.trace(u,axis1=0,axis2=2),np.diag([a,b]),"right")


def restricted(x):
    return sum(m@x@m.conj().transpose(0,2,1) for m in maps)


def singulars(x):
    # Real linear map on all traceless products, with normalized basis.
    T = comm(x,directions).reshape(9,16)
    return np.linalg.svd(np.concatenate([T.real,T.imag],axis=1),compute_uv=False)


def pair_test(A, B, global_ok, cross_ok):
    validate(A)
    validate(B)
    require(norm1(A-B)>tol, "distinct")
    G,H0 = D@A@D.T, D@B@D.T
    E,C,O = G[:2,:2],G[:2,2:],G[2:,2:]
    F,T,U = H0[:2,:2],H0[:2,2:],H0[2:,2:]
    h = E[0,0]-F[0,0]
    tests = [C-T, O-U+h*I, comm(E,E-F), (E-F+h*I)@C]
    criterion = all(norm1(x)<tol for x in tests)
    require(criterion == global_ok == (norm1(comm(A,B))<tol), "global criterion")
    cross = norm1(A-B-h*W)<tol and norm1(C)<tol
    require(cross == cross_ok, "cross criterion")
    vals = norm1(comm(restricted(A),restricted(B)))
    if cross_ok:
        check(vals, 0, "common basis")
    else:
        require(np.min(vals)>1e-14, "noncommutation")
    return vals


def examples():
    for e in [1e-2,1e-3,1e-4,1e-5]:
        R = pi+e*H
        vals = pair_test(R,pi,False,False)
        check(vals,2*e*g*np.sqrt(k)*(1-2*q),"commutator on physical pairs")
        check(norm1(comm(pi,R)),2*e*r,"global commutator")
        F = norm1(root(R)@root(pi))
        exact = sum(f*np.sqrt(a*a+b*b+2*np.sqrt(a*b*(a*b-(e/f)**2))) for f in [a,b])
        check(F,exact,"separable fidelity")
        s = singulars(R)
        require(s[-1]>tol, "global null space")
        local = min(singulars(x)[-1] for x in restricted(R))
        require(local>1e-14,"local null space")
        print(f"eps={e:.0e} F={F:.12f} global norm={2*e*r:.9g} min local norm={vals.min():.9g}")
    # The SAME mixed state against arbitrarily close distinct alternatives.
    R = pi+.01*H
    S = pi+.010001*H
    pair_test(R,S,False,False)
    print(f"Fixed eps=.01 vs .010001, F={norm1(root(R)@root(S)):.14f}")
    # Aligned even coherences can commute globally while changing locally.
    pair_test(logical(.04,.01),logical(.04,.02),True,False)
    # Nonaligned phases in the even block.
    pair_test(logical(.04,.01j),logical(.04,.02),False,False)
    pair_test(logical(.04,.01,.03),logical(.05,.01,.03),True,True)
    # Rank-one C, exceptional global direction, never commutes at cross pairs.
    A = logical(.04,0,0,.003,.003)
    B = logical(.05,.02,0,.003,.003)
    pair_test(A,B,True,False)
    pair_test(logical(.04,.001j,0,.003,.003),B,False,False)
    require(singulars(A)[-1]<tol and singulars(A)[-2]>tol,"one free line")
    # Rank one C, empty P with singular complement, neither sign is feasible.
    d = .04
    l = np.sqrt(d*(b-d)*(a-d)/(1-2*d))
    A = logical(d,-d,0,l,l)
    validate(A)
    require(np.linalg.matrix_rank(A,tol)==2,"singular complement")
    P = np.outer([1,0,0,1],[1,0,0,1])/2
    check(comm(A,P),0,"aligned kernel")
    for h in (-.001,.001):
        require(np.linalg.eigvalsh(A+h*(4*P-np.eye(4)))[0]<-tol,"blocked line")
    # C=0 and both positivity bounds tight. Changing z alone commutes globally.
    w = np.sqrt((a-d)*(b-d))
    pair_test(logical(d,d,w),logical(d,0,w),True,False)
    print("Structured controls and 272-site-pair checks pass")


def general():
    V = np.diag(1/np.sqrt(np.diag(pi)))
    for _ in range(128):
        v = np.einsum("i,ijk->jk",rng.normal(size=9),directions)
        R = pi-.65*v/np.linalg.eigvalsh(V@v@V)[0]
        validate(R)
        require(np.linalg.matrix_rank((D@R@D.T)[:2,2:],tol)==2, "block rank")
        s = singulars(R)
        require(s[-1]>tol, "nontrivial kernel")
        # Recover the sectors from the marginals after arbitrary basis changes.
        U = np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
        K = U @ np.diag([0,1,-1,0]) @ U.conj().T
        E = np.eye(4)-K@K
        O = K@K
        C = E@(U@R@U.conj().T)@O
        check(np.linalg.svd(C,compute_uv=False)[:2],
              np.linalg.svd((D@R@D.T)[:2,2:],compute_uv=False), "basis invariance")
        T = comm(U@R@U.conj().T,U@directions@U.conj().T).reshape(9,16)
        check(np.linalg.svd(np.c_[T.real,T.imag],compute_uv=False),s,"kernel invariance")
    print("128 general mixed states and simultaneous basis changes pass")


if __name__ == "__main__":
    print(f"seed={seed} tolerance={tol:g}")
    examples()
    general()
    print("PASS")
