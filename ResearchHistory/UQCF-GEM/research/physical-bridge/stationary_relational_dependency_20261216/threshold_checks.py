"""Seeded two-sign tests in the 00,01,10,11 logical group basis.

F is root fidelity, including for subnormalized positive blocks. The signs
label alternative alignments on the same support. No dynamics is simulated.
Run with Python 3 and NumPy. All comparisons use double precision.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import product
import numpy as np

SEED = 2026121702
TOL, ZERO = 1e-10, 1e-14
rng = np.random.default_rng(SEED)
a, b = 8/67, 59/67
r = b-a
floor = np.sqrt(b*r)
left, right = np.diag([b, a]), np.diag([a, b])
pi = np.kron(left, right)
Z = np.diag([1., 1., -1., -1.])
P0 = (np.eye(4)+Z)/2
errors = []


def require(label, ok):
    if not ok:
        raise AssertionError(label)


def check(label, found, expected=0.):
    delta = np.max(np.abs(np.asarray(found)-expected))
    require((label, delta), np.isfinite(delta) and delta < TOL)
    errors.append(delta)


def root(A):
    vals, V = np.linalg.eigh(A)
    require("positive semidefinite", vals[0] >= -ZERO)
    # Suppress roundoff on exact null directions in singular controls.
    return (V*np.sqrt(np.where(vals > ZERO, vals, 0.))) @ V.conj().T


def norm1(A):
    return np.linalg.svd(A, compute_uv=False).sum(axis=-1)


def F(A, B):
    return norm1(root(A) @ root(B))


def logical(d, z=0., w=0., L=0., M=0.):
    H = np.array([[0, L, M, z], [0, 0, w, -M], [0, 0, 0, -L],
                  [0, 0, 0, 0]], dtype=complex)
    return np.diag([d, b-d, a-d, d])+H+H.conj().T


def pure(phase):
    v = np.array([0, np.sqrt(b), phase*np.sqrt(a), 0])
    return np.outer(v, v.conj())


def verify(A, B, equality=False):
    for H in (A, B):
        check("Hermiticity", H, H.conj().T)
        H4 = H.reshape(2, 2, 2, 2)
        check("left marginal", np.trace(H4, axis1=1, axis2=3), left)
        check("right marginal", np.trace(H4, axis1=0, axis2=2), right)
    U, V = root(A), root(B)
    f, flip = norm1(U @ V), F(A, Z @ B @ Z)
    check("signed trace norm", flip, norm1(U @ Z @ V))
    mean = (f+flip)/2
    compressed = norm1(U @ P0 @ V)
    block = F(A[:2, :2], B[:2, :2])
    check("compression identity", compressed, block)
    check("triangle inequality", min(0., mean-compressed))
    d, e = A[0, 0].real, B[0, 0].real
    bound = (b/a)*(a-d)*(a-e) + (b-2*a)*(2*np.sqrt(d*e)-d*e/a)
    check("scalar gap", min(0., block**2-b*r-bound))
    check("scalar nonnegativity", min(0., bound))
    check("two-sign floor", min(0., mean-floor))
    if equality:
        check("opposite corners", sorted([d, e]), [0., a])
        check("both signs attain", [f, flip], floor)
    else:
        require("strict away from the opposite corners", mean > floor+TOL)
    return f, flip


def draw(boundary):
    # Draw a complex Hermitian direction preserving both marginals.
    # Stop at or short of the first singular matrix on the ray.
    base = logical(rng.uniform(.03, .97)*a)
    h = rng.normal(size=9)
    H = logical(h[0], *(h[1::2]+1j*h[2::2]))-logical(0.)
    W = np.diag(np.diag(base).real**(-.5))
    scale = 1. if boundary else rng.uniform(.1, .97)
    A = base - scale*H/np.linalg.eigvalsh(W @ H @ W)[0]
    require("sample rank", np.linalg.matrix_rank(A, tol=ZERO) == 4-int(boundary))
    return A


def cross_norms(A, B):
    # Each restriction traces out all sites except one from each group.
    def frames(f):
        return np.diag([1., np.sqrt(f)]), np.array([[0., np.sqrt(1-f)], [0., 0.]])
    values = []
    for i, j in product(range(1, 17), range(17, 34)):
        ops = [np.kron(K, L) for K, L in product(frames(i*i/1496), frames(j*j/11033))]
        R, S = [sum(K @ H @ K.T for K in ops) for H in (A, B)]
        values.append(norm1(R @ S-S @ R))
    return np.array(values)


def match(phase, target):
    plus, other = pure(1.), pure(phase)

    def states(t):
        return (1-t)*plus+t*pi, (1-t*t)*other+t*t*pi

    lo, hi = 0., 1.
    require("initial bracket", F(*states(lo)) < target < F(*states(hi)))
    for _ in range(50):
        mid = (lo+hi)/2
        if F(*states(mid)) < target:
            lo = mid
        else:
            hi = mid
    t = (lo+hi)/2
    A, B = states(t)
    f, flip = verify(A, B)
    check("matched fidelity", f, target)
    for H in (A, B):
        require("positive definite", np.linalg.eigvalsh(H)[0] > TOL)
    if phase == 1j:
        check("same match after sign reversal", flip, target)
    else:
        require("sign-dependent alignment", flip > f+TOL)
    minima = [cross_norms(A, H).min() for H in (B, Z @ B @ Z)]
    require("all cross pairs noncommuting for either sign", min(minima) > TOL)
    print(f"phase={phase} t={t:.15f} F={f:.15f} F_flip={flip:.15f}")
    print(f"  Least commutator norms on 272 pairs per sign {minima[0]:.10g} {minima[1]:.10g}")


def main():
    print(f"seed={SEED} tolerance={TOL:g} singular cutoff={ZERO:g}")
    print(f"sqrt(br)={floor:.15f}")
    # Opposite endpoints include maximal, intermediate and zero coherence.
    corner = [logical(0., w=s*np.sqrt(a*b)) for s in (0., .4j, -1.)]
    corner += [logical(a, z=s*a) for s in (0., -.6, 1j)]
    for i, j in product(range(6), repeat=2):
        verify(corner[i], corner[j], equality=((i < 3) != (j < 3)))
    print("Corner tests 36 | opposite-corner equalities 18")
    # Opposite L values maximize the adverse coherence term in the block.
    grid = np.linspace(0., a, 33)
    for i, j in product(range(len(grid)), repeat=2):
        d, e = grid[i], grid[j]
        verify(logical(d, L=np.sqrt(d*(a-d))), logical(e, L=-np.sqrt(e*(a-e))),
               equality=({i, j} == {0, 32}))
    print("Maximal opposite block coherences 33 x 33 | equalities 2")
    for j in range(512):
        verify(draw(j >= 256), draw(j >= 384))
    print("Complex random pairs | ranks 4/4 256 | 3/4 128 | 3/3 128")
    f, flip = verify(pure(1.), pure(-1.))
    check("opposite sharp signs", [f, flip], [r, 1.])
    print(f"Opposite pure alternatives F={f:.15f} F_flip={flip:.15f}")
    A, B = logical(a/4), logical(3*a/4)
    target, flip = verify(A, B)
    check("diagonal reference", target, .9754616295531111)
    check("diagonal sign invariance", flip, target)
    require("full-rank diagonal pair", min(np.diag(A).real.min(), np.diag(B).real.min()) > TOL)
    check("every cross pair commutes", cross_norms(A, B))
    print(f"Full-rank commuting reference F={target:.15f} F_flip={flip:.15f}")
    match(-1., target)
    match(1j, target)
    print(f"Maximum absolute residual {max(errors):.3g}")
    print("PASS")


if __name__ == "__main__":
    main()
