"""Phase closure and static compatibility on 33 sites. Python 3 and NumPy."""
from itertools import combinations, product
import numpy as np

SEED, TOL = 2026121710, 5e-10
rng = np.random.default_rng(SEED)
a, b = 8/67, 59/67
n = np.arange(1., 34.)**2 / 12529
idx = np.array(list(product(range(16), range(17))))
g = n[idx[:, 0]] / a
k = n[idx[:, 1]+16] / b
scale = np.stack([(g*k)**2, (g*k)**2, g**3*k**2,
                  g**2*k**3, (g*k)**3], axis=-1)
residuals = []


def require(test, name):
    if not test:
        raise AssertionError(name)


def check(x, y, name):
    err = np.max(np.abs(np.asarray(x)-y))
    require(np.isfinite(err) and err < TOL, (name, err))
    residuals.append(err)


def make(d, L, M, z, w):
    A = np.array([[0, L, M, z], [0, 0, w, -M],
                  [0, 0, 0, -L], [0, 0, 0, 0]], complex)
    return np.diag([d, b-d, a-d, d])+A+A.conj().T


def adj(X):
    return X.swapaxes(-1, -2).conj()


def exchange():
    ii, jj, kk = np.array(list(combinations(range(33), 3))).T
    internal = (ii >= 16) | (kk < 16)
    require(internal.sum() == 1240 and (~internal).sum() == 4216, 'triangle counts')
    for c in (0., .3+.4j, 1j):
        U = np.zeros((33, 2), complex)
        U[:16, 0], U[16:, 0], U[16:, 1] = 1, c, np.sqrt(1-abs(c)**2)
        U *= np.exp(2j*np.pi*rng.random((33, 1)))
        G = U.conj() @ U.T
        check(np.abs(G[:16, 16:]), abs(c), 'cross magnitudes')
        loop = G[ii, jj]*G[jj, kk]*G[kk, ii]
        check(loop, np.where(internal, 1, abs(c)**2), 'exchange products')
    for eps in np.linspace(.0001, .499, 128):
        # Three unit vectors. The two given squared moduli exceed 1-eps.
        u, v = np.sqrt(1-eps*rng.random(2))
        z = np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
        U = np.array([[u, np.sqrt(1-u*u), 0], [1, 0, 0],
                      [v, z*np.sqrt(1-v*v), np.sqrt((1-abs(z)**2)*(1-v*v))]])
        G = U.conj() @ U.T
        p = G[0, 1]*G[1, 2]*G[2, 0]
        require(abs(G[2, 0]) >= 1-2*eps-TOL, 'near overlap')
        require(abs(np.angle(p)) <= np.arcsin(eps/(1-eps))+TOL, 'near phase')
        check(np.linalg.det(G), 1-u*u-v*v-abs(G[2, 0])**2+2*p.real, 'Gram')
    print('Exchange Gram matrices: 1240 internal and 4216 mixed triangles per case')
    print('3 exact-overlap cases, 128 near-overlap cases: PASS')


def cycles(H):
    def loop(indices):
        return np.prod([H[..., i, j] for i, j in zip(indices, indices[1:])], axis=0)
    first, second = loop([0, 1, 3, 0]), loop([0, 1, 2, 0])
    check(loop([0, 2, 3, 0]), first, 'even trace cancellation')
    check(loop([1, 2, 3, 1]), second, 'odd trace cancellation')
    return np.stack([first, second, loop([0, 1, 2, 3, 0]),
                     loop([0, 2, 1, 3, 0]), loop([0, 1, 3, 2, 0])], axis=-1)


def frames(ratio):
    Y = np.zeros((len(ratio), 2, 2))
    X = np.zeros_like(Y)
    X[:, 0, 0], X[:, 1, 1] = 1, np.sqrt(ratio)
    Y[:, 0, 1] = np.sqrt(1-ratio)
    return X, Y


maps = [np.einsum('nij,nkl->nikjl', X, Y).reshape(-1, 4, 4)
        for X, Y in product(frames(g), frames(k))]


def restrict(H):
    require(np.linalg.eigvalsh(H).min() > -TOL, 'PSD')
    R = sum(V@H@adj(V) for V in maps)
    # Separate checks of the actual marginals, including complex phases.
    loc = R.reshape(-1, 2, 2, 2, 2)
    for marginal, occ in [(loc.trace(axis1=2, axis2=4), a*g),
                          (loc.trace(axis1=1, axis2=3), b*k)]:
        target = np.zeros_like(marginal)
        target[:, 0, 0], target[:, 1, 1] = 1-occ, occ
        check(marginal, target, 'site densities')
    check(R[:, 3, 3]/(g*k), H[3, 3], 'inverse d')
    check(R[:, 0, 1]/(g*np.sqrt(k)), H[0, 1], 'inverse L')
    check(R[:, 0, 2]/(k*np.sqrt(g)), H[0, 2], 'inverse M')
    check(R[:, 0, 3]/np.sqrt(g*k), H[0, 3], 'inverse z')
    check(R[:, 1, 2]/np.sqrt(g*k), H[1, 2], 'inverse w')
    C = cycles(H)
    check(cycles(R)/scale, C, 'all loop products')
    for i in np.flatnonzero(abs(C)>1e-13):
        check(cycles(R)[:, i]/(C[i]*scale[:, i]), 1, 'relative phase and size')
    return R


def expanded(H, R):
    # Direct expansion into strings with at most one excitation per group.
    # Reconstruct each pair by grouping equal outside-site bit patterns.
    def embedding(weights):
        V = np.zeros((len(weights)+1, 2))
        V[0, 0], V[1:, 1] = 1, np.sqrt(weights/weights.sum())
        return V
    V = np.kron(embedding(n[:16]), embedding(n[16:]))
    F = V@H@adj(V)
    left, right = np.indices((17, 18)).reshape(2, -1)
    for h, (i, j) in enumerate(idx):
        on_i, on_j = left == i+1, right == j+1
        local = 2*on_i.astype(int)+on_j.astype(int)
        out = 18*np.where(on_i, 0, left)+np.where(on_j, 0, right)
        # Each pair of retained bits has at most one representative per outside string.
        lookup = np.full((4, 306), -1)
        lookup[local, out] = np.arange(306)
        padded = np.pad(F, ((0, 1), (0, 1)))
        direct = padded[lookup[:, None, :], lookup[None, :, :]].sum(axis=-1)
        check(direct, R[h], 'independent partial trace')


def family():
    eps = a*a/5
    angles = 2*np.pi*np.arange(16)/16
    for alpha, beta in product(angles, repeat=2):
        H = make(a*b, eps, eps, -eps*np.exp(-1j*alpha), eps*np.exp(1j*beta))
        require(np.linalg.eigvalsh(H)[0] >= a*a-3*eps-TOL, 'free-angle family')
        check(cycles(H)[:2]/eps**3, np.exp(1j*np.array([alpha, beta])), 'free angles')
    print('256 combinations at common entry magnitudes: PASS')
    controls = [make(a*b, 0, 0, 0, 0), make(0, 0, 0, 0, np.sqrt(a*b))]
    for mask in product([0, 1], repeat=4):
        data = eps*np.array(mask)*np.exp(2j*np.pi*rng.random(4))
        controls.append(make(a*b, *data))
    for _ in range(30):
        data = rng.normal(size=4)+1j*rng.normal(size=4)
        data *= eps/np.max(abs(data))
        controls.append(make(a*b, *data))
    for H in controls:
        R = restrict(H)
        p = np.exp(2j*np.pi*rng.random((272, 4)))
        # Independent rephasing of all four basis rays leaves each individual
        # loop product invariant. The full matrix pattern needs product phases.
        Y = p[:, :, None]*R*p[:, None, :].conj()
        C = cycles(H)
        for j in np.flatnonzero(abs(C)>1e-13):
            check(cycles(Y)[:, j]/(C[j]*scale[:, j]), 1., 'rephasing')
    print(f'{len(controls)} states x 272 pairs, all supports and five cycle products: PASS')


def branches():
    # An interior control and the sharp endpoint of PHASE_FEASIBILITY.md.
    z = (-844+12j*np.sqrt(431))/275
    w = (5+1j*np.sqrt(431))/2
    for W in (10.6, np.sqrt(114)):
        H = make(4/67, np.sqrt(32/5)/67, np.sqrt(8/5)/67, z/67, w*W/(67*abs(w)))
        U, V = restrict(H), restrict(H.conj())
        expanded(H, U)
        check(U.conj(), V, 'pairwise conjugates')
        check(np.linalg.eigvalsh(U), np.linalg.eigvalsh(V), 'pairwise spectra')
        c, d = cycles(U)[:, 0], cycles(V)[:, 0]
        require(np.all(c.imag > 0) and np.all(d.imag < 0), 'strict signs at every pair')
        first = c/abs(c)
        other = d/abs(d)
        check(first, first[0], 'all first branch')
        check(other, other[0], 'all other branch')
        mixed = abs(first[:, None]-other[None, :])
        require(np.all(mixed > .1), 'incompatible opposite signs')
        disjoint = (idx[:, None, 0] != idx[None, :, 0]) & (idx[:, None, 1] != idx[None, :, 1])
        require(disjoint.sum()//2 == 32640, 'disjoint count')
    print('2 expanded 306-string states with 272 independently reduced pairs each: PASS')
    print('2 conjugate controls, including all 32640 disjoint cross-pair comparisons: PASS')


if __name__ == '__main__':
    print(f'seed={SEED} tolerance={TOL:g}')
    check([n[:16].sum(), n[16:].sum()], [a, b], 'inherited group weights')
    exchange()
    family()
    branches()
    print(f'Maximum checked residual {max(residuals):.3g}')
    print('PASS')
