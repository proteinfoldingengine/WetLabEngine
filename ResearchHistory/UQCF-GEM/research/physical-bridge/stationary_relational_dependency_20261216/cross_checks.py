"""Finite two-site checks for the weighted 16 + 17 split.

Logical basis 00, 01, 10, 11.  z = rho[00,11], w = rho[01,10].
F denotes root fidelity and D half the trace norm of the difference.
The matrices used for restriction implement a partial trace on the original
weighted excitation support. No physical evolution or readout is simulated.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import product
import numpy as np

SEED = 16122705
TOL = 1e-10
ROOT_CUTOFF = 1e-14  # roundoff on exact null directions in global inputs
rng = np.random.default_rng(SEED)
a, b = 8/67, 59/67
r = b-a
p, q = (np.array(list(product(range(1, 17), range(17, 34)))).T**2)/12529
g, k = p/a, q/b
Z = np.diag([1., -1.])
ZZ = np.kron(Z, Z)
P00 = np.diag([1., 0., 0., 0.])
errors = []


def require(label, ok):
    if not ok:
        raise AssertionError(label)


def check(label, actual, expected=0.):
    error = np.max(np.abs(np.asarray(actual)-expected))
    require((label, error), np.isfinite(error) and error < TOL)
    errors.append(error)


def norm1(M):
    return np.linalg.svd(M, compute_uv=False).sum(axis=-1)


def root(M):
    vals, U = np.linalg.eigh(M)
    require("global positivity", vals.min() >= -ROOT_CUTOFF)
    return (U*np.sqrt(np.where(vals > ROOT_CUTOFF, vals, 0.))) @ U.conj().T


def logical(d, z=0., w=0., L=0., M=0.):
    A = np.array([[0, L, M, z], [0, 0, w, -M], [0, 0, 0, -L],
                  [0, 0, 0, 0]], dtype=complex)
    return np.diag([d, b-d, a-d, d])+A+A.conj().T


def traceless_direction(d, z, w, L, M):
    return logical(d, z, w, L, M)-logical(0.)


def frames(f):
    keep = np.zeros((len(f), 2, 2))
    lower = np.zeros_like(keep)
    keep[:, 0, 0] = 1
    keep[:, 1, 1] = np.sqrt(f)
    lower[:, 0, 1] = np.sqrt(1-f)
    return keep, lower


# All 272 restricted pairs, each with four partial-trace factors.
maps = [np.einsum("nij,nkl->nikjl", A, B).reshape(-1, 4, 4)
        for A, B in product(frames(g), frames(k))]


def reduce_sites(A):
    check("Hermitian", A, A.conj().T)
    check("left marginal", np.trace(A.reshape(2,2,2,2), axis1=1, axis2=3), np.diag([b,a]))
    check("right marginal", np.trace(A.reshape(2,2,2,2), axis1=0, axis2=2), np.diag([a,b]))
    R = sum(V @ A @ V.transpose(0, 2, 1) for V in maps)
    check("local normalization", np.trace(R, axis1=1, axis2=2), 1.)
    check("local left", R[:, 2, 2]+R[:, 3, 3], p)
    check("local right", R[:, 1, 1]+R[:, 3, 3], q)
    floor = ((1-k)*r)[:, None, None]*P00
    check("common positive operator", np.minimum(np.linalg.eigvalsh(R-floor), 0.))
    return R


def pair(A, B, commute, d_min=None, diagonal_gap=False):
    Aroot, Broot = root(A), root(B)
    F = norm1(Aroot @ Broot)
    check("global overlap lower bound", min(0., F-r))
    R, S = reduce_sites(A), reduce_sites(B)
    # Horizontal concatenation gives factors B_R with R=B_R B_R^dagger.
    # QR of the adjoint reduces to four rows without taking the square
    # root of a tiny local eigenvalue. Singular values give root fidelity.
    def adjoint_factor(T):
        adj = np.concatenate([V @ T for V in maps], axis=-1).conj().transpose(0,2,1)
        return np.linalg.qr(adj, mode="r")
    AR, BS = adjoint_factor(Aroot), adjoint_factor(Broot)
    check("R from factors", AR.conj().transpose(0,2,1) @ AR, R)
    check("S from factors", BS.conj().transpose(0,2,1) @ BS, S)
    local_F = norm1(AR @ BS.conj().transpose(0,2,1))
    check("site fidelity floor", np.minimum(local_F-(1-2*p), 0.))
    check("fidelity monotonicity", np.minimum(local_F-F, 0.))
    if d_min == 0.:
        check("sharp site fidelity", local_F, 1-2*p)
    D = norm1(A-B)/2
    require("distinct alternatives", D > TOL)
    local_D = norm1(R-S)/2
    check("local lower bound", np.minimum(local_D-g*k*D, 0.))
    check("local upper bound", np.maximum(local_D-D, 0.))
    if diagonal_gap:
        check("saturation on diagonal differences", local_D, g*k*D)

    diff = A-B
    predicted = (norm1(diff-np.diag(np.diag(diff))) < TOL and
                 norm1(A @ ZZ-ZZ @ A) < TOL and norm1(B @ ZZ-ZZ @ B) < TOL)
    require("global criterion vs construction", predicted == commute)
    comm_norms = norm1(R @ S-S @ R)
    if commute:
        check("all commute", comm_norms)
    elif diagonal_gap:
        # A common inter-parity block C and a ZZ difference yield a
        # positive but potentially tiny norm. Resolve it by relative error.
        expected = 8*g*k*abs(diff[0,0])*np.maximum(
            g*np.sqrt(k)*abs(A[0,1]), k*np.sqrt(g)*abs(A[0,2]))
        require("nonzero inter-parity control", np.all(expected > 0))
        check("inter-parity norm ratio", comm_norms/expected, 1.)
        print(f"Common inter-parity coherence | least norm {comm_norms.min():.10g}")
    else:
        require("none commute", np.all(comm_norms > TOL))

    if d_min is not None:
        d = d_min
        check("minimum root fidelity", F, r)
        expected = 4*np.sqrt(g*k)*((1-p-q)*d+(q-p)*np.sqrt((a-d)*(b-d)))
        check("minimum-pair commutator norm", comm_norms, expected)
        if d == a:
            check("d=a globals commute", A @ B, B @ A)
    return comm_norms


def main():
    require("addresses", len(g) == 272 and np.all((q > p) & (p+q < 1)))
    check("trace preservation", sum(V.transpose(0,2,1) @ V for V in maps), np.eye(4))
    print(f"seed={SEED} tolerance={TOL:g} root cutoff={ROOT_CUTOFF:g}")
    print("Sites 1-16 x 17-33 | 272 pairs per case")
    # Rank at most one in each parity block, with opposite off-diagonals.
    # Include the d=0 and d=a limits, real signs and independent phases.
    minima = []
    for j in range(17):
        d = a*j/16
        z = d*np.exp(1j*rng.uniform(-np.pi, np.pi))
        w = np.sqrt((a-d)*(b-d))*np.exp(1j*rng.uniform(-np.pi, np.pi))
        values = pair(logical(d,z,w), logical(d,-z,-w), False, d_min=d)
        minima.append(values.min())
        if j in (0,8,16):
            print(f"F=r at d={j}/16 a | min/max site commutator norms "
                  f"{values.min():.10g} {values.max():.10g}")
    # Commuting closures are not confined to diagonal joint states.
    pair(logical(0.), logical(a), True, diagonal_gap=True)
    pair(logical(a/3, .007j, .01-.003j),
         logical(2*a/3, .007j, .01-.003j), True, diagonal_gap=True)
    # A common coherence between parity sectors defeats local commutation
    # even though the difference remains proportional to ZZ.
    pair(logical(a/3, L=.004j, M=.003),
         logical(2*a/3, L=.004j, M=.003), False, diagonal_gap=True)
    # Same diagonal, varying only inter-parity, outer or exchange entries.
    base = logical(a/2)
    pair(base, logical(a/2, L=.004j, M=.003), False)
    pair(base, logical(a/2, z=.01j), False)
    pair(base, logical(a/2, w=.01j), False)
    print("Controls | all commute 2 | none commute 4 | diagonal gap equalities 3")
    # Whiten a general Hermitian direction with zero marginal traces.
    pi = logical(a*b)
    W = np.diag(np.diag(pi).real**(-.5))
    def draw(same_diag=False):
        t = rng.normal(size=9)
        H = traceless_direction(0. if same_diag else t[0],
                                 *(t[1::2]+1j*t[2::2]))
        A = pi - rng.uniform(.25, .95)*H/np.linalg.eigvalsh(W @ H @ W)[0]
        require("strictly positive random input", np.linalg.eigvalsh(A)[0] > 0)
        return A
    for j in range(128):
        same = j >= 64
        A, B = draw(same), draw(same)
        if same:
            check("identical diagonals", np.diag(A), np.diag(B))
        pair(A, B, False)
    print("Complex full-rank cases | general 64 | shared diagonal 64")
    print(f"F=r grid size {len(minima)} | least commutator norm {min(minima):.10g}")
    print(f"Total alternatives {(len(minima)+6+128)*2} | site comparisons {(len(minima)+6+128)*len(g)}")
    print("Root fidelity floor 1-2p | equality at d=0 on minimum pair")
    print(f"Maximum residual (including norm ratio) {max(errors):.3g}")
    print("PASS")


if __name__ == "__main__":
    main()
