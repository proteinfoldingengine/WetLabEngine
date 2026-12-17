"""RELAXED_PHASES.md. Deterministic checks of the constructive completion."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from itertools import combinations, product

n = np.arange(1., 34.)**2/12529
cross = list(product(range(16), range(16, 33)))
inside = [ij for G in (range(16), range(16, 33)) for ij in combinations(G, 2)]
rng = np.random.default_rng(2026121713)
tol = 2e-11


def verify(test, label):
    if not test:
        raise AssertionError(label)


def near(x, y, label):
    verify(np.max(abs(np.asarray(x)-y)) < tol, label)


def diag(p):
    return np.diag([1-p, p])


def pair(p, q, alpha, beta):
    h = min(p, 1-p)*min(q, 1-q)/4
    z, w = -h*np.exp(-1j*alpha), h*np.exp(1j*beta)
    T = np.array([[0, h, h, z], [0, 0, w, -h], [0, 0, 0, -h], [0, 0, 0, 0]])
    H = np.kron(diag(p), diag(q))+T+T.conj().T
    verify(np.linalg.eigvalsh(H)[0] >= h-tol, 'positive pair')
    J = H.reshape(2, 2, 2, 2)
    near(J.trace(axis1=1, axis2=3), diag(p), 'first site')
    near(J.trace(axis1=0, axis2=2), diag(q), 'second site')
    return H, h


def loops(R):
    return np.array([R[0, 1]*R[1, 3]*R[3, 0], R[0, 1]*R[1, 2]*R[2, 0]])


def sites():
    verify(len(cross) == 272 and len(inside) == 256, 'counts')
    for eta in [.5, .01, 1e-6, 1e-10]:
        for i, j in inside:
            p, q = n[i], n[j]
            v = np.array([0, np.sqrt(q), np.sqrt(p), 0])
            R = ((1-eta)*(np.diag([1-p-q, 0., 0., 0.])+np.outer(v, v))
                 + eta*np.kron(diag(p), diag(q)))
            near(R[1, 2]/np.sqrt(p*q), 1-eta, 'internal overlap')
            near((R[3, 3]-p*q)/(p*q), eta-1, 'identifiable')
            verify(np.linalg.eigvalsh(R)[0] > 0, 'internal positivity')
        for i, j in cross:
            p, q = n[i], n[j]
            angles = rng.uniform(-np.pi, np.pi, 2)
            H, h = pair(p, q, *angles)
            P = np.kron(diag(p), diag(q))
            R = P+(eta/len(cross))*(H-P)
            near(R.diagonal(), P.diagonal(), 'diagonal')
            near(loops(R)/(eta*h/len(cross))**3, np.exp(1j*angles), 'phases')
            near(np.linalg.eigvalsh(R), np.linalg.eigvalsh(R.conj()), 'conjugate spectra')
            verify(abs(loops(R)[0].imag) > 0, 'distinct conjugates')
        print(f'eta={eta:g} 256 internal pairs and 272 independent phase pairs: PASS')


def reduce_to(R, keep):
    m = int(np.log2(len(R)))
    rest = [i for i in range(m) if i not in keep]
    order = list(keep)+rest
    A = R.reshape([2]*(2*m)).transpose(order+[i+m for i in order])
    d = 2**len(keep)
    return A.reshape(d, 2**len(rest), d, 2**len(rest)).trace(axis1=1, axis2=3)


def small():
    # Construct the complete six-site density, including all spectator factors.
    p = np.array([.04, .07, .09, .13, .21, .26])
    def group(q):
        v = np.zeros(8)
        v[[4, 2, 1]] = np.sqrt(q)
        R = np.outer(v, v)
        R[0, 0] = 1-q.sum()
        return R
    base = np.kron(group(p[:3]), group(p[3:]))
    eta = .02
    edges = list(product(range(3), range(3, 6)))
    terms = []
    for i, j in edges:
        H, _ = pair(p[i], p[j], np.pi/2, np.pi/3)
        order = [i, j]+[t for t in range(6) if t not in (i, j)]
        K = H
        for t in order[2:]:
            K = np.kron(K, diag(p[t]))
        inv = list(np.argsort(order))
        terms.append(K.reshape([2]*12).transpose(inv+[i+6 for i in inv]).reshape(64, 64))
    all_pairs = list(combinations(range(6), 2))
    groups = [(0, 1, 2), (3, 4, 5)]
    for mask in range(2**len(edges)):
        R = (1-eta)*base+eta/9*sum(K.conj() if (mask>>i)&1 else K
                                  for i, K in enumerate(terms))
        near(np.trace(R), 1, 'trace')
        verify(np.linalg.eigvalsh(R)[0]>0, 'full global rank')
        parts = [reduce_to(R, ij) for ij in all_pairs]
        spectrum = np.linalg.eigvalsh(np.array(parts))
        marginal = np.stack([reduce_to(R, G) for G in groups])
        if mask == 0:
            ref = spectrum, marginal, R.diagonal(), parts
        near(spectrum, ref[0], 'all pair spectra')
        near(marginal, ref[1], 'group densities')
        near(R.diagonal(), ref[2], 'full populations')
        for i, edge in enumerate(edges):
            j = all_pairs.index(edge)
            sign = -1 if (mask>>i)&1 else 1
            verify(np.sign(loops(parts[j])[0].imag) == sign, 'independent signs')
            near(parts[j], ref[3][j] if sign==1 else ref[3][j].conj(), 'full pair')
    print('Six sites, 512/512 sign assignments at common group states and pair spectra: PASS')



def one_edge():
    eta = 1e-6
    for cut in list(range(1,16))+list(range(17,33)):
        if cut < 16:
            groups = [range(cut), range(cut,16), range(16,33)]
        else:
            groups = [range(16,cut), range(cut,33), range(16)]
        mass = [sum(n[list(s)]) for s in groups]
        a, b, c = mass
        v = np.zeros(4)
        v[[2,1]] = np.sqrt([a,b])
        base = np.kron(np.outer(v,v)+np.diag([1-a-b,0,0,0]), diag(c))
        T, _ = pair(a, c, np.pi/2, 0)
        S, _ = pair(b, c, -np.pi/2, 0)
        first = np.kron(T,diag(b)).reshape([2]*6).transpose(0,2,1,3,5,4).reshape(8,8)
        R = (1-eta)*base+eta/2*(first+np.kron(diag(a),S))
        verify(np.linalg.eigvalsh(R)[0] > 0, 'three-group positivity')
        near(reduce_to(R,(0,1))[1,2]/np.sqrt(a*b),1-eta,'one relaxed edge')
        for u in [0,1]:
            H = reduce_to(R,(u,2))
            verify(loops(H)[0].imag*(1-2*u)>0,'opposite phases')
            # Each retained pair of sites has a positive scale factor.
            for i,j in product(groups[u],groups[2]):
                g,k = n[i]/mass[u],n[j]/c
                def factors(x):
                    return np.diag([1,np.sqrt(x)]),np.array([[0,np.sqrt(1-x)],[0,0]])
                maps = [np.kron(X,Y) for X,Y in product(factors(g),factors(k))]
                site = sum(K@H@K.T for K in maps)
                near(loops(site)/((g*k)**2*loops(H)),1,'phase within subgroup')
    print('All 31 single-edge relaxations, opposite phases across the split: PASS')


if __name__ == '__main__':
    sites()
    small()
    one_edge()
