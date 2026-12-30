"""Independent controls for v15.17 through v15.21. Python 3.10+, NumPy.
Run with OPENBLAS_NUM_THREADS=1 python prior.py. No archive imports or I/O.
"""
import json
import os
from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from itertools import permutations, product
from math import comb

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

eye = np.eye(16)
pauli = dict(I=np.eye(2), X=np.fliplr(np.eye(2)), Y=np.array([[0,-1j],[1j,0]]),
             Z=np.diag([1,-1]))


def op(word):
    return reduce(np.kron, map(pauli.get, word))


def rot(h, extent):
    d, v = np.linalg.eigh(h)
    return (v * np.exp(-1j * extent * d)) @ v.conj().T


def trdist(x):
    return np.abs(np.linalg.eigvalsh(x)).sum()/2


# Frozen terms, seed and controller from the v15.21 nested vendor/v1513.py
# and adaptive.py. All labels are ordered A1, A2, B1, B2.
g = op('YYYY')
u = rot(.39*op('ZIZI') + .27*op('IZIZ') + .17*op('YIII'), .9)
a1 = rot(.47*op('YIII') + .19*op('ZXII'), .65)
a2 = rot(.41*op('IYII') + .17*op('ZXII'), .55)
b1 = rot(.37*op('IIYI') + .23*op('IIZX'), -.45)
b2 = rot(.43*op('IIIY') + .13*op('IIZX'), .70)
moves = [a1, a2, b1] + [rot(op('IIIY'), s) @ b2 for s in (.6, -.6)]
rho = u @ ((.9*np.ones((16,16)) + .1*eye)/16) @ u.conj().T
sigma = rho/2 + (eye - np.trace(g @ rho)*g)/32
idx = np.arange(16)
schedules = [p for p in permutations(range(4)) if p.index(0)<p.index(1)
             and max(p.index(0),p.index(2))<p.index(3)]
assert len(schedules) == 5
errors, corrected, bases = [], [], []
for schedule in schedules:
    f = np.zeros((16,16), complex)
    for r in idx:
        k = eye
        p = q = decoded = 1.
        for e in schedule:
            gate = moves[e + int(e == 3 and r >= 8)]
            k = (((idx ^ r) & (8 >> e)) == 0)[:,None]*(gate @ k)
            h = k.conj().T @ k
            p1, q1 = (np.trace(h @ t).real for t in (rho,sigma))
            decoded1 = 2*q1 - np.trace(h).real/16
            assert min(p,q,decoded)>1e-10
            errors.append(abs(2*q1/q - .5 - p1/p))
            corrected.append(abs(decoded1/decoded - p1/p))
            if schedule == (2,0,1,3) and r == 1 and e == 3:
                example = [round(float(z),7) for z in (p1/p, 2*q1/q-.5, decoded1/decoded)]
            p, q, decoded = p1, q1, decoded1
        f[r] = k[r]
    assert np.linalg.norm(f @ f.conj().T - eye)<1e-10
    bases.append(f)
assert max(np.linalg.norm(t-f) for t in bases)<1e-10
assert len(errors)==320 and round(float(max(errors)),7)==.1440793
assert max(corrected)<1e-10
assert example == [.7821137, .6380344, .7821137]
delta = np.array([[0.,1.],[1.,0.]])
h2 = np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
pinch = lambda z: np.diag(np.diag(z))
phase = [round(float(trdist(pinch(h2 @ t @ h2.T))),10) for t in (delta,pinch(delta))]
assert phase == [1,0]

# Work in the completed label basis. A partition closes under U exactly
# when its blocks already absorb every row-block's column support.
motions = [u] + moves
assert all(np.linalg.norm(t@g-g@t)<1e-10 for t in motions)
family = [f @ t @ f.conj().T for t in motions]
masks = [(idx[:,None] ^ idx) & m == 0 for m in range(16)]
parity = f @ g @ f.conj().T
outside = [format(i,'04b') for i,m in enumerate(masks) if np.linalg.norm(m*parity)>1e-9]
assert outside == ['0000','0001']
assert max(np.linalg.norm(m*parity) for m in masks[2:])<1e-11


def finish(t, m):
    b = abs(t)
    assert not np.any((b>1e-12)&(b<1e-9))
    s = b >= 1e-9
    while True:
        n = m | (s.T @ m @ s) | (s @ m @ s.T) | (m @ m)
        if np.array_equal(m,n):
            return int(m.sum())
        m = n


def rank(x):
    d = np.linalg.svd(x, compute_uv=False)
    assert not np.any((d>1e-11)&(d<1e-8))
    return int((d>=1e-8).sum())


def orbit(t):
    # For each adjoint eigenvalue group, rank the projected matrix units.
    # Use orthonormal bases inside degenerate eigenspaces.
    vals, v = np.linalg.eig(t)
    def clusters(y):
        left = np.ones(len(y), bool)
        while left.any():
            delta = abs(y - y[left][0])
            assert not np.any((delta>1e-10)&(delta<1e-7))
            group = delta<1e-10
            left[group] = False
            yield group
    for group in clusters(vals):
        v[:,group] = np.linalg.qr(v[:,group])[0]
    assert np.linalg.norm(v.conj().T @ v - eye)<1e-10
    # Entry (a,b) of v* Eij v is conjugate(v_ia) times v_jb.
    change = np.kron(v.conj(),v).T
    buckets = list(clusters(np.kron(vals.conj(), vals)))
    return [sum(rank(change[block][:,m.ravel()]) for block in buckets) for m in masks]


algebras = [[finish(t,m) for m in masks] for t in family]
linear = [orbit(t) for t in family]
assert all(l<=a for ls,aa in zip(linear,algebras) for l,a in zip(ls,aa))
classes = Counter('same' if size==m.sum() else 'full' if size==256 else 'partial'
                  for sizes in algebras for m,size in zip(masks,sizes))
assert classes == dict(same=17, full=38, partial=41)
assert algebras[0]==[256]*16
# A finite lower-bound certificate by conjugating the diagonal seed along
# fixed words. Symmetry supplies an upper bound for every finite word.
rng = np.random.default_rng(1521)
w = eye
rows = []
for _ in range(100):
    rows.extend((w.conj()[:,:,None] * w[:,None,:]).reshape(16,256))
    w = family[rng.integers(6)] @ w
dimension = rank(np.asarray(rows))
assert dimension == 255
both = [dimension + int(format(i,'04b') in outside) for i in range(16)]
smaller = int((np.array(linear)<np.array(algebras)).sum() + sum(s<256 for s in both))
assert smaller==92

# Characters of all 256 unsigned Pauli labels against all errors.
labels = [''.join(z) for z in product('IXYZ', repeat=4)]
def sign(a,b):
    return (-1)**sum(x!='I' and y!='I' and x!=y for x,y in zip(a,b))
c = [p for p in labels if p not in ('IIII','YYYY') and sign(p,'YYYY')==1]
anti = [e for e in labels if sign(e,'YYYY')==-1]
sums = {e:sum(sign(p,e) for p in c) for e in labels}
assert all(sums[e]==(126 if e in ('IIII','YYYY') else 0 if e in anti else -2)
           for e in labels)
gains = {p:Q(1,2)+Q(sum(sign(p,e) for e in anti),256) for p in labels}
assert gains['IIII']==1 and gains['YYYY']==0
assert all(gains[p]==Q(1,2) for p in labels if p not in ('IIII','YYYY'))
# Delta between two opposite parity sectors. Projection subtracts g/16
# from a pure +Y product, yielding a forbidden negative eigenvalue.
v = reduce(np.kron,[np.array([1,1j])/np.sqrt(2)]*4)
assert abs(np.linalg.eigvalsh(np.outer(v,v.conj())-g/16)[0]+1/16)<1e-10
F = a1.conj().T @ np.diag(idx<8) @ a1
O = 2*F-eye
assert np.linalg.norm(O@g+g@O)<1e-10 and np.linalg.norm(O@O-eye)<1e-10
witness = [(2*T+eye)/32 for T in (F,eye-F)]
gap = trdist(witness[0]-witness[1])
assert abs(gap-.5)<1e-10
assert all(abs(np.linalg.eigvalsh(t)[0]-1/32)<1e-10 for t in witness)
assert max(abs(np.trace(F@t)-p) for t,p in zip(witness,[.75,.25]))<1e-10
tails = {str(n):str(sum(comb(n,k)*Q(1,4)**k*Q(3,4)**(n-k)
                       for k in range(n//2+1,n+1))) for n in (1,3,15)}
print(json.dumps(dict(motion_order=['pretime','A1','A2','B1','B2(0)','B2(1)'],
                      masks='0000 through 1111 in binary order', closure=dict(classes),
                      qubit_phase_distances=phase, algebra=algebras, linear=linear,
                      all_six=both, masks_probing_parity=outside,
                      strictly_smaller=smaller, minimum_projected_eigenvalue='-1/16',
                      character_sum_counts=dict(Counter(sums.values())),
                      gain_counts=dict(Counter(map(str,gains.values()))),
                      first_event=dict(distance='1/2',minimum_eigenvalue='1/32',
                                       minimax_error='1/4',majority_errors=tails),
                      conditional=dict(checks=len(errors), naive_max_error=round(float(max(errors)),7),
                                       example_ideal_naive_corrected=example,
                                       corrected_error_below=1e-10)),indent=2))
