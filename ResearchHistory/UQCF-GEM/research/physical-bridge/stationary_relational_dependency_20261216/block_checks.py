"""Unnormalized conditional blocks, two groups and all site pairs. NumPy only."""
import os
for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"
from itertools import combinations, product
import numpy as np

SEED, TOL = 2026121703, 1e-10
rng = np.random.default_rng(SEED)
a, b, r = 8/67, 59/67, 51/67
cross = list(product(range(1, 17), range(17, 34)))
p, q = np.array(cross).T**2 / 12529
g, k = p/a, q/b
err = []


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def check(x, y, label):
    e = np.max(np.abs(x-y))
    require(e < TOL, (label, e))
    err.append(e)


def logical(d, z=0, w=0, L=0, M=0):
    h = np.array([[0,L,M,z], [0,0,w,-M], [0,0,0,-L], [0,0,0,0]], complex)
    return np.diag([d,b-d,a-d,d]) + h + h.conj().T


def tensor(A, B):
    return np.einsum("nij,nkl->nikjl", A, B).reshape(-1, 4, 4)


def frames(f):
    keep = np.zeros((len(f), 2, 2))
    lower = np.zeros_like(keep)
    keep[:,0,0], keep[:,1,1], lower[:,0,1] = 1, np.sqrt(f), np.sqrt(1-f)
    return keep, lower


# Four partial-trace factors on the two occupied group supports.
maps = [tensor(A,B) for A,B in product(frames(g),frames(k))]


def adj(A):
    return A.conj().swapaxes(-1,-2)


def comm(A, B):
    return np.linalg.svd(A@B-B@A, compute_uv=False).sum(axis=-1)


def diagnostics(X):
    R0, R1 = X[:,:2,:2], X[:,2:,2:]
    L0, L1 = X[:,::2,::2], X[:,1::2,1::2]
    C = X[:,[0,3]][:,:,[1,2]]
    return comm(R0,R1), comm(L0,L1), np.linalg.svd(C,compute_uv=False)


def check_state(A):
    require(np.linalg.eigvalsh(A).min() > TOL, "full rank")
    sites = sum(V@A@adj(V) for V in maps)
    X = np.concatenate([A[None], sites])
    # Index zero is the group state. The other 272 indices are cross pairs.
    left, right = X[:,::2,::2]+X[:,1::2,1::2], X[:,:2,:2]+X[:,2:,2:]
    for marginal, occ in [(left,np.r_[a,p]), (right,np.r_[b,q])]:
        expected = np.array([np.diag([1-x,x]) for x in occ])
        check(marginal, expected, "conditional blocks sum to marginal")
    R, L, s = diagnostics(X)
    u, v = abs(A[0,1]), abs(A[0,2])
    f, h = np.r_[1,g*np.sqrt(k)], np.r_[1,k*np.sqrt(g)]
    dr, dl = np.r_[r,1-2*q], np.r_[r,1-2*p]
    for obs, gap, scale, val in [(R,dr,f,u), (L,dl,h,v)]:
        check(obs, 2*gap*scale*val, "commutator formula")
        require(np.all((obs>TOL) == (val>0)), "direction on all 272 pairs")
    check(s, np.c_[f*u+h*v, abs(f*u-h*v)], "singular values")
    check(s.sum(axis=1), np.maximum(R/dr,L/dl), "block trace norms")
    check(s[0].sum(), np.maximum(R/(dr*f),L/(dl*h)), "global norm from each pair")
    rank = np.sum(s>TOL, axis=1)
    check(rank, (R+L>TOL).astype(int)+(abs(R/dr-L/dl)>TOL), "block ranks")

    # Rotate each subsystem independently, then recover its eigenrays.
    def basis():
        size = (len(X),2,2)
        return np.linalg.qr(rng.normal(size=size)+1j*rng.normal(size=size))[0]
    U = tensor(basis(),basis())
    Y = U@X@adj(U)
    A0 = np.linalg.eigh(Y[:,::2,::2]+Y[:,1::2,1::2])[1]
    B0 = np.linalg.eigh(Y[:,:2,:2]+Y[:,2:,2:])[1]
    V = tensor(A0,B0)
    for val, ref in zip(diagnostics(adj(V)@Y@V), (R,L,s)):
        check(val, ref, "independent local bases")
    return X, rank


def all_pairs(X):
    pairs = dict(zip(cross,X[1:]))
    for group in [range(1,17),range(17,34)]:
        for i,j in combinations(group,2):
            v = np.array([0,j,i,0])/np.sqrt(12529)
            pairs[i,j] = np.outer(v,v)+np.diag([1-v@v,0,0,0])
    require(len(pairs)==528, "all unordered pairs")
    H = np.array(list(pairs.values()))
    pt = H.reshape(-1,2,2,2,2).swapaxes(2,4).reshape(-1,4,4)
    largest = np.linalg.eigvalsh(pt)[:,0].max()
    require(largest < -TOL, "all partial transposes have a negative eigenvalue")
    ranks = np.linalg.matrix_rank(H,tol=TOL)
    edges = {key for key,t in zip(pairs,ranks) if t==2}
    # Equality with the two complete subgraphs certifies both components.
    require(edges==set(pairs)-set(cross) and np.sum(ranks==4)==272, "16/17 recovery")
    return largest


def main():
    print(f"seed={SEED} tolerance={TOL:g} | unnormalized conditional blocks")
    check(sum(adj(V)@V for V in maps), np.eye(4), "partial trace factors")
    X, Y = [check_state(logical(d,d/2,w))[0] for d,w in [(1/67,1/4),(2/67,1/5)]]
    for i,H in enumerate([X,Y],1):
        print(f"C=0 control {i} | rank-2 cliques 16,17 | 528 negative partial "
              f"transposes | largest minimum eigenvalue {all_pairs(H):.10g}")
    vals = comm(X,Y)
    require(vals.min()>TOL, "noncommutation globally and at every cross pair")
    print(f"Control commutator trace norms | global {vals[0]:.10g} | "
          f"least of 272 cross pairs {vals[1:].min():.10g}")
    # Both one-direction cases, equal magnitudes and a local rank drop.
    for u,v in [(1j,0),(0,1j),(1,1j),(1,1j*np.sqrt(g[0]/k[0]))]:
        _, rank = check_state(logical(a*b,L=.002*u,M=.002*v))
        print(f"Directions R,L={int(bool(u))},{int(bool(v))} | C rank {rank[0]} | "
              f"local C rank 1 on {np.sum(rank[1:]==1)} of 272 pairs")
    pi = logical(a*b)
    W = np.diag(np.diag(pi).real**(-.5))
    for _ in range(64):
        h = rng.normal(size=9)
        H = logical(h[0],*(h[1::2]+1j*h[2::2]))-logical(0)
        check_state(pi-.7*H/np.linalg.eigvalsh(W@H@W)[0])
    print("64 random complex states + 6 controls | both directions and basis "
          "changes on 70 group states and 19040 cross pairs")
    print(f"Maximum residual {max(err):.3g}")
    print("PASS")


if __name__ == "__main__":
    main()
