"""Exploratory finite checks for two groups of saturated pairs. Python + NumPy.

Standard binary basis 00,01,10,11. z = rho[10,01]. Half trace norm
measures distance from the product of the two retained group states.
No time evolution, statistical simulation or global phase choice is inferred.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from functools import reduce
from itertools import combinations
import numpy as np

rng = np.random.default_rng(16122699)
tol = 1e-10
residuals = []


def check(label, x, expected=0):
    e = np.max(np.abs(np.asarray(x) - np.asarray(expected)))
    if not np.isfinite(e) or e > tol:
        raise ValueError((label, e, x, expected))
    residuals.append(e)


def density(rho):
    check("Hermitian", rho, rho.conj().T)
    check("trace", np.trace(rho), 1)
    check("positive", min(0., np.linalg.eigvalsh(rho)[0]))


def ray(v):
    return np.outer(v, np.conj(v))


def single(a):
    return np.diag([1-a, a])


def distance(x, y):
    return np.linalg.svd(x-y, compute_uv=False).sum()/2


def marginal(rho, keep):
    n = len(rho).bit_length()-1
    order = list(keep) + [i for i in range(n) if i not in keep]
    d = 2**len(keep)
    x = rho.reshape([2]*(2*n)).transpose(order+[n+i for i in order])
    return np.trace(x.reshape(d, len(rho)//d, d, -1), axis1=1, axis2=3)


def embedding(p):
    # The two columns are the vacuum and the normalized group excitation.
    v = np.zeros((2**len(p), 2))
    v[0, 0] = 1
    for i, a in enumerate(p):
        v[1 << (len(p)-1-i), 1] = np.sqrt(a/p.sum())
    return v


def support(p, cut):
    # Reconstruct the simultaneous equality kernel in the full binary space.
    n = len(p)
    V = np.kron(embedding(p[:cut]), embedding(p[cut:]))
    check("isometry", V.T@V, np.eye(4))
    eye = np.eye(2**n)
    lower = np.array([[0., 1.], [0., 0.]])
    F = [reduce(np.kron, (lower if i == j else np.eye(2) for j in range(n)))
         for i in range(n)]
    N = sum(f.T@f for f in F)
    H = np.zeros_like(eye)
    for i in range(n-1):
        if i+1 != cut:
            d = F[i]/np.sqrt(p[i]) - F[i+1]/np.sqrt(p[i+1])
            H += d.T@d
    for penalty, basis in [(H, V), (H+(N-eye)@(N-eye), V[:, 1:3])]:
        eigen, vec = np.linalg.eigh(penalty)
        kernel = vec[:, np.abs(eigen) < tol]
        check("support projector", kernel@kernel.T, basis@basis.T)
    return V, N


def block(a, delta, z):
    t = np.diag([delta, 1-a-delta, a-delta, delta]).astype(complex)
    t[2, 1], t[1, 2] = z, np.conj(z)
    return t


def examples(a):
    b = 1-a
    yield "product", np.kron(single(a), single(b))
    for h in range(9):
        delta = min(a, b)*h/8
        ceiling = np.sqrt(max(0., (a-delta)*(b-delta)))
        yield "diagonal", block(a, delta, 0)
        for phase in np.linspace(0, 2*np.pi, 12, endpoint=False):
            for f in (0.43, 1.):
                yield "disk", block(a, delta, f*ceiling*np.exp(1j*phase))

    # Include states with coherence between different occupation sectors.
    for _ in range(32):
        x, y, w, z = rng.normal(size=4)+1j*rng.normal(size=4)
        upper = np.array([[0, x, y, w], [0, 0, z, -y],
                          [0, 0, 0, -x], [0, 0, 0, 0]], complex)
        perturb = upper + upper.conj().T
        delta = min(a, b)*rng.uniform(.1, .9)
        base = block(a, delta, 0)
        scale = .9*np.min(base.diagonal().real)/np.linalg.norm(perturb)
        yield "general", base + scale*perturb

    if a == .5:
        # Every case is maximally entangled, including the even-sector control.
        for delta in np.linspace(0., .5, 17):
            phi, theta = rng.uniform(0, 2*np.pi, 2)
            v = [np.sqrt(delta), np.sqrt(.5-delta)*np.exp(1j*theta),
                 np.sqrt(.5-delta)*np.exp(1j*phi), -np.sqrt(delta)*np.exp(1j*(phi+theta))]
            yield "degenerate", ray(v)


def physical(weights, cut):
    p = np.array(weights, dtype=float)/sum(weights)
    a, b = p[:cut].sum(), p[cut:].sum()
    V, N = support(p, cut)
    product = np.kron(single(a), single(b))
    counts = [0, 0, 0]
    for tag, t in examples(a):
        density(t)
        check("L", marginal(t, [0]), single(a))
        check("R", marginal(t, [1]), single(b))
        delta, z = t[3, 3].real, t[2, 1]
        check("diagonal", t.diagonal(), [delta, b-delta, a-delta, delta])
        check("disk bound", max(0., abs(z)**2-(a-delta)*(b-delta)))
        rho = V@t@V.T
        density(rho)
        check("physical mean", np.trace(N@rho), 1)
        check("physical variance", np.trace(N@N@rho)-1, 2*delta)
        for i, pop in enumerate(p):
            check("local density", marginal(rho, [i]), single(pop))
        left = marginal(rho, range(cut))
        right = marginal(rho, range(cut, len(p)))
        D = distance(rho, np.kron(left, right))
        check("distance isometric", D, distance(t, product))
        check("distance lower", min(0., D-2*abs(delta-a*b)))
        if tag in ("diagonal", "product"):
            check("distance attained", D, 2*abs(delta-a*b))
        if tag == "product":
            check("independence", [D, delta, z], [0, a*b, 0])
        pure = abs(np.trace(t@t)-1) < tol
        exact = delta < tol
        if pure:
            if abs(a-b) > tol:
                check("nondegenerate pure", [delta, abs(z)], [0, np.sqrt(a*b)])
            else:
                check("degenerate pure", [abs(z), abs(t[0, 3])], [.5-delta, delta])
        if exact:
            check("sharp distance", D, a*b+max(a*b, abs(z)))
            check("purity", np.trace(t@t), a*a+b*b+2*abs(z)**2)
            pt = t.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
            check("partial transpose", np.linalg.eigvalsh(pt), np.sort([a,b,abs(z),-abs(z)]))
        for i,j in combinations(range(len(p)), 2):
            pair = marginal(rho, [i,j])
            scale = np.sqrt(p[i]*p[j])
            if i < cut <= j:
                check("cross population", pair[3,3], delta*p[i]*p[j]/(a*b))
                check("cross exchange", pair[2,1]/scale, z/np.sqrt(a*b))
                if exact:
                    m = p[i]*p[j]
                    check("site pair distance", distance(pair, np.kron(single(p[i]),single(p[j]))),
                          m+max(m, abs(z)*scale/np.sqrt(a*b)))
            else:
                check("internal", [pair[3,3],pair[2,1]], [0, scale])
        counts[0] += 1
        counts[1] += int(exact)
        counts[2] += int(pure)
    print(f"{len(p)} sites cut {cut}, states {counts[0]}, exact N {counts[1]}, pure {counts[2]}")


def reduction(s):
    # Directly tracing out the other sites of a group in its two-column support.
    return (np.diag([1., np.sqrt(s)]), np.array([[0., np.sqrt(1-s)], [0., 0.]]))


def path_cut():
    # Analytic reductions, never a 2**33 dimensional reconstruction.
    w = np.arange(1,34)**2
    p = w/w.sum()
    a, b = p[:16].sum(), p[16:].sum()
    check("cut", [w.sum(), a, b, 2*a*b, a*a+b*b],
          [12529, 8/67, 59/67, 944/4489, 3545/4489])
    cases = [np.kron(single(a),single(b)), block(a,0,0)]
    cases += [block(a,0,np.sqrt(a*b)*phase) for phase in (1, -1, 1j)]
    for t in cases:
        density(t)
        for i in range(16):
            for j in range(16,33):
                ops = [np.kron(u,v) for u in reduction(p[i]/a) for v in reduction(p[j]/b)]
                pair = sum(k@t@k.T for k in ops)
                density(pair)
                check("cross singles", marginal(pair,[0]), single(p[i]))
                check("cross singles", marginal(pair,[1]), single(p[j]))
                if t[3,3] > 0:
                    check("cross product", pair, np.kron(single(p[i]), single(p[j])))
                else:
                    check("cross no doubles", pair[3,3])
                    check("cross phase", pair[2,1]/np.sqrt(p[i]*p[j]), t[2,1]/np.sqrt(a*b))
                    check("cross covariance", pair[3,3]-pair[1::2,1::2].trace()*
                          pair[2:,2:].trace(), -p[i]*p[j])
    print("33-site cut 16, a=8/67, b=59/67, 272 cross pairs x 5 analytic controls")
    print("Product variance = minimum exact-number trace distance = 944/4489")


if __name__ == "__main__":
    physical([1,4,1,4], 2)
    physical([1,4,9,16,25], 2)
    path_cut()
    print(f"Maximum absolute residual {max(residuals):.3g}")
    print("PASS")
