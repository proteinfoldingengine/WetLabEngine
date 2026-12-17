"""Numerical checks for OVERLAP_RECURSION.md. Python 3 and NumPy only."""
import os
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "1"

from itertools import combinations
from functools import reduce
import numpy as np

rng = np.random.default_rng(16122698)
tol = 1e-10
errors = []


def check(label, a, b=0):
    d = np.max(np.abs(np.asarray(a) - np.asarray(b)))
    if not np.isfinite(d) or d >= tol:
        raise ValueError((label, d))
    errors.append(d)


def require(label, ok):
    if not ok:
        raise ValueError(label)


def ray(x):
    return np.outer(x, x.conj())


def marginal(rho, *keep):
    count = len(rho).bit_length()-1
    perm = list(keep) + [k for k in range(count) if k not in keep]
    x = rho.reshape([2]*(2*count)).transpose(perm + [count+j for j in perm])
    d = 2**len(keep)
    return np.trace(x.reshape(d, len(rho)//d, d, -1), axis1=1, axis2=3)


def density(rho):
    check("Hermitian", rho, rho.conj().T)
    check("unit trace", np.trace(rho), 1)
    check("positive", min(0, np.linalg.eigvalsh(rho)[0]))


def single(n):
    return np.diag([1-n, n])


def test_singles(rho, n):
    density(rho)
    for i, pop in enumerate(n):
        check("single", marginal(rho, i), single(pop))


def complex_unit():
    return np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())


def phase(a=0, b=0):
    # A, B', C in binary order. B' exchanges labels on the occupied plane.
    v = np.zeros(8, complex)
    v[[4, 2, 1]] = [2*np.exp(1j*a), 3, np.exp(1j*b)]
    return ray(v/np.sqrt(14))


def scores(rho):
    # Return to original B for the two Bell contractions.
    x = np.arange(8) ^ 2
    original = rho[np.ix_(x, x)]
    bell = np.array([1, 0, 0, 1])/2  # compression of d=4, unrenormalized
    odd = np.array([0, -1, 1, 0])/np.sqrt(2)
    ab, bc, ac = [marginal(original, *k) for k in [(0, 1), (1, 2), (0, 2)]]
    return np.real([bell@ab@bell, bell@bc@bell, odd@ac@odd, bell@ac@bell])


def loss(blocks, t):
    u, v, w = blocks[:2,:2], blocks[:2,2:], blocks[2:,2:]
    return np.block([[u+(1-t*t)*w, t*v], [t*v.conj().T, t*t*w]])


def edge_penalty(i, j):
    # Independent support test using forbidden rays on two sites.
    bad = np.array([0., -amp[i], amp[j], 0.])
    pair = ray(bad)/np.dot(bad, bad) + np.diag([0., 0., 0., 1.])
    k = 3-i-j
    perm = np.argsort([i,j,k]).tolist()
    return np.kron(pair, np.eye(2)).reshape([2]*6).transpose(
        perm+[3+h for h in perm]).reshape(8,8)


amp = np.array([2., 3., 1.])
n = amp**2/14
ref = phase()
test_singles(ref, n)
target = np.array([25/56, 2/7, 1/28])
check("reference", scores(ref), [*target, 9/56])
edges = [(0,1), (1,2), (0,2)]
penalties = [edge_penalty(i, j) for i, j in edges]
for u, v in combinations(range(3), 2):
    eigen, vec = np.linalg.eigh(penalties[u]+penalties[v])
    check("support", vec[:,eigen<tol]@vec[:,eigen<tol].T,
          ref+np.diag([1.]+[0.]*7))

for h, (i, j) in enumerate(edges):
    k = 3-i-j
    separate = marginal(np.kron(marginal(ref,i,j), single(n[k])),
                        *np.argsort([i,j,k]))
    test_singles(separate, n)
    check("pair preserved", marginal(separate,i,j), marginal(ref,i,j))
    require("one tight", np.array_equal(np.abs(scores(separate)[:3]-target)<tol,
          np.arange(3)==h))
    for z in (i,j):
        check("independent", marginal(separate,z,k), np.kron(single(n[z]),single(n[k])))
    if h == 1:
        check("BC-only control", scores(separate), [55/392, 2/7, 31/196, 67/392])

for a in np.linspace(0, np.pi, 17):
    for b in np.linspace(0, np.pi, 17):
        rho = phase(a, b)
        test_singles(rho, n)
        check("phases", scores(rho), [(13+12*np.cos(a))/56,
              (10+6*np.cos(b))/56, (5-4*np.cos(a-b))/28, 9/56])
        if b == 0:
            check("BC unchanged", marginal(rho,1,2), marginal(ref,1,2))
print("Reference, 3 support intersections, 3 isolated pairs, 289 phase controls")

# Sweep all three support rules on mixed states, using the logical pair basis.
def embedding(i,j):
    k = 3-i-j
    mat = np.zeros((8,4))
    for bit in (0,1):
        base = bit << (2-k)
        mat[base, 2*bit] = 1
        for site in [i,j]:
            mat[base+(1 << (2-site)), 2*bit+1] = amp[site]/np.hypot(amp[i],amp[j])
    return mat


def logical(k, s, x, y):
    z = n[k]
    return np.array([[s,0,0,x],[0,1-z-s,y,0],[0,np.conj(y),z-s,0],
                     [np.conj(x),0,0,s]], dtype=complex)


for i, j in [(1,0), (1,2), (0,2)]:
    k = 3-i-j
    embed = embedding(i,j)
    for h in range(128):
        s = min(n[k],1-n[k])*rng.random()
        x = s*complex_unit()
        y = np.sqrt((1-n[k]-s)*(n[k]-s))*complex_unit()
        rho = embed@logical(k,s,x,y)@embed.T
        test_singles(rho, n)
        check("block map", marginal(rho,j,k),loss(marginal(rho,i,k),amp[j]/amp[i]))
        if (i,j)==(1,2):
            p,q,tau,r = scores(rho)
            check("forced BC", marginal(rho,1,2), marginal(ref,1,2))
            check("joint", 56*p+84*tau,28-12*14*s/5)
            check("joint y", 28*tau,5-14*s/5-28*y.real/np.sqrt(10))
            check("extra score", 4*r, 9/14+s/5+2*x.real/np.sqrt(10))
            require("extra bounds", abs(r-49/280) <= np.sqrt(10)/70+tol)
embed = embedding(1,2)
for sign in [-1,1]:
    s = 4/14
    rho = embed@logical(0,s,sign*s,0)@embed.T
    test_singles(rho, n)
    p,q,tau,r = scores(rho)
    check("AC sharp", r, (49+sign*4*np.sqrt(10))/280)
    check("joint low", p+1.5*tau,23/70)
check("joint high", target[0]+1.5*target[2], 1/2)
print("384 complex mixed support cases, both joint and diagnostic endpoints")

# Nonextremal angle inequality and exact attainments.
for i in range(33):
    for j in range(33-i):
        a, b = np.pi*i/32, np.pi*j/32
        p,q,tau,_ = scores(phase(a,-b))
        check("angular saturation", [56*p,56*q,28*tau],
              [13+12*np.cos(a),10+6*np.cos(b),5-4*np.cos(a+b)])

base = reduce(np.kron, map(single,n))
for h in range(256):
    # Perturb all off-diagonals differing in >=2 bits, preserving the singles.
    z = rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
    z += z.conj().T
    for i in range(8):
        for j in range(8):
            if (i^j).bit_count()<2:
                z[i,j] = 0
    mixed = base + 0.75*np.min(np.diag(base))*z/np.linalg.norm(z)
    f = rng.random()
    rho = f*mixed + (1-f)*phase(*rng.uniform(-np.pi,np.pi,2))
    test_singles(rho,n)
    p,q,tau,_ = scores(rho)
    a,b = np.arccos([(56*p-13)/12,(56*q-10)/6])
    require("angle bound", 28*tau <= 5-4*np.cos(min(np.pi,a+b))+tol)
for z in np.linspace(3/8,1/2,257)[1:]:
    qmax = (np.sqrt(z)+np.sqrt(3*(.5-z)))**2/4
    require("threshold", qmax < 3/8)
print("561 sharp angle cases, 256 full-rank mixtures, 256 support-only bounds")

# Any extension of the pure reference must factor. Check the support and a mixed D.
d = np.array([[.6,.2j],[-.2j,.4]])
ext = np.kron(ref,d)
density(ext)
check("reference retained", marginal(ext,0,1,2), ref)
for i in range(3):
    check("extension independent", marginal(ext,i,3), np.kron(single(n[i]),d))


def closure(size, links):
    out = np.eye(size,dtype=bool)
    for i,j in links:
        out[i,j] = out[j,i] = True
    counts = []
    while True:
        new = (out@out) & ~out
        if not new.any():
            return out, counts
        counts.append(int(new.sum()//2))
        out |= new


def components(size, links):
    groups = [{i} for i in range(size)]
    for i,j in links:
        left = next(g for g in groups if i in g)
        right = next(g for g in groups if j in g)
        if left is not right:
            left |= right
            groups.remove(right)
    return [sorted(g) for g in groups]


def product_w(size, links, weights):
    blocks, order = [], []
    for group in components(size,links):
        v = np.zeros(2**len(group))
        for k,i in enumerate(group):
            v[1<<(len(group)-1-k)] = weights[i]
        block = ray(v)
        block[0,0] = 1-v@v
        blocks.append(block)
        order.extend(group)
    return marginal(reduce(np.kron,blocks), *np.argsort(order))


pairs = list(combinations(range(5),2))
weights = np.arange(1,6)/np.sqrt(55)
for mask in range(1<<len(pairs)):
    links = [ij for h,ij in enumerate(pairs) if (mask>>h)&1]
    reach, _ = closure(5,links)
    rho = product_w(5,links,weights)
    test_singles(rho,weights**2)
    for i,j in pairs:
        pair = marginal(rho,i,j)
        check("component saturation", pair[1,2],weights[i]*weights[j]*reach[i,j])
        if not reach[i,j]:
            check("cross product",pair,np.kron(single(weights[i]**2),single(weights[j]**2)))

# Larger controls use an independent kernel calculation in the single-excitation sector.
for size in [9,17,33]:
    weights = np.arange(1,size+1,dtype=float)
    weights /= np.linalg.norm(weights)
    for cut in [None, size//2-1]:
        links = [(i,i+1) for i in range(size-1) if i != cut]
        reach, rounds = closure(size,links)
        c = np.zeros((len(links),size))
        for h,(i,j) in enumerate(links):
            c[h,i], c[h,j] = weights[j], -weights[i]
        _, sv, vh = np.linalg.svd(c,full_matrices=True)
        kernel = vh[np.count_nonzero(sv>tol):].T
        proj = kernel@kernel.T
        diag = np.sqrt(np.diag(proj))
        check("kernel",proj/np.outer(diag,diag),reach.astype(float))
        split = 0 if cut is None else (cut+1)*(size-cut-1)
        check("independent pairs",np.sum(~reach)//2,split)
        print(f"Path {size}, cut {cut}, newly inferred pairs {rounds}, cross pairs not forced {split}")
print("Pure extension control, all 1024 five-site graphs and 10240 pairs")
print(f"Maximum absolute residual {max(errors):.3g}")
print("PASS")
