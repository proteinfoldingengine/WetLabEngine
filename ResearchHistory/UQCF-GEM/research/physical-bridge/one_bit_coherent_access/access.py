"""Reproduce the binary record test. NumPy and the three frozen helpers suffice."""
import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path

import numpy as np

PINS = {
    'weak_ray.py': '1fb8d150a2e1373a094346dcceb8886e7b37ae65',
    'record_dilation.py': '2b722dc944b0c36361265fcdc6e37bc2d841067b',
    'atomic_actualization.py': '3861dcad6b21d5f29a2888603fa94bb32e6d3c2c',
}
for filename, expected in PINS.items():
    data = Path(__file__).with_name(filename).read_bytes()
    assert hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest() == expected

from atomic_actualization import apply_branch, minimal_face_path
from record_dilation import isometry_from_kraus
from weak_ray import kraus, projector

rng = np.random.default_rng(361362)
counts = Counter()
errors = {}


def check(label, actual, target):
    residual = float(np.linalg.norm(np.asarray(actual) - np.asarray(target)))
    assert residual < 1e-9, (label, residual)
    counts[label] += 1
    errors[label] = max(residual, errors.get(label, 0))


def adjoint(a):
    return a.conj().T


def outer(vector):
    return np.outer(vector, vector.conj())


def random_basis(d):
    return np.linalg.qr(rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d)))[0]


def coefficient(d, eta):
    return 1 - (np.sqrt(1 + (d-1)*eta) - np.sqrt(1-eta))**2/(d+1)


def compact(d, a):
    identity = np.eye(d)
    ops = [np.sqrt(a)*identity]
    for left, right in itertools.product(identity, repeat=2):
        ops.append(np.sqrt((1-a)/d)*np.outer(left, right))
    rotation = random_basis(len(ops))
    return np.einsum('ij,jkl->ikl', rotation, ops)


def choi(ops):
    # Each row stores one vectorized Kraus matrix, logical index first.
    rows = ops.transpose(0, 2, 1).reshape(len(ops), -1)
    return rows.T @ rows.conj()


def negativity(block, r, d):
    pt = block.reshape(r, d, r, d).transpose(2, 1, 0, 3).reshape(r*d, r*d)
    return float(-np.minimum(0, np.linalg.eigvalsh(pt)).sum())


def verify_flag(ops, embedding, a, raw=False):
    d, r = embedding.shape
    b = (1-a)/d
    p = a + b/r
    code_vector = embedding.T.reshape(-1)
    expected = a*outer(code_vector) + b*np.eye(d*r)
    stacked = isometry_from_kraus(tuple(ops))
    check('isometry', adjoint(stacked) @ stacked, np.eye(d))
    restricted = (stacked @ embedding).reshape(len(ops), d, r)
    rows = restricted.reshape(len(ops), d*r)
    check('unread_choi', choi(restricted), expected)
    # The top left singular vector is obtained from the actual record array.
    left, singular, _ = np.linalg.svd(rows, full_matrices=False)
    check('record_spectrum', singular**2/r, [p] + [b/r]*(d*r-1))
    flag = left[:, 0]
    if raw:
        # Thin contraction avoids a dense 1728 by 1728 pointer projector.
        yes = np.outer(flag, flag.conj() @ rows)
        no = rows - yes
    else:
        success, failure = minimal_face_path(outer(flag), 1.)
        yes, no = success @ rows, failure @ rows
        record = rows @ adjoint(rows)/r
        check('face_success', np.trace(apply_branch(success, record)), p)
        check('face_sum', np.trace(apply_branch(failure, record)), 1-p)
    good = choi(yes.reshape(-1,d,r))
    bad = choi(no.reshape(-1,d,r))
    check('reference_recovered', good, p*outer(code_vector))
    check('complement', bad, b*(np.eye(d*r)-outer(code_vector)/r))
    check('both_outcomes', good+bad, expected)
    check('entanglement_correct_flag', negativity(good/r,r,d), p*(r-1)/2)
    check('complement_positivity_pt', negativity(bad/r,r,d), 0)
    # Inaccessible genuine label + independent matched placeholder.
    blind_good, blind_bad = p*expected, (1-p)*expected
    for live, blind in ((good,blind_good),(bad,blind_bad)):
        check('same_frequency', np.trace(live), np.trace(blind))
    check('blind_carrier', blind_good+blind_bad, good+bad)
    check('blind_negativity', negativity(blind_good/r,r,d)+negativity(blind_bad/r,r,d),
          (r-1)/2*max(0,a-b))
    check('blind_success_full_rank', np.linalg.matrix_rank(blind_good,tol=1e-10), d*r)
    return flag, p


def verify_cross_block(d, r, a, embedding):
    # Include the minimal possible row-space intersection and generic filters.
    identity = np.eye(d)
    traceless = np.eye(r*r) - outer(np.eye(r).reshape(-1))/r
    b = (1-a)/d
    channel = a*outer(embedding.T.reshape(-1)) + b*np.eye(d*r)
    for f, g in [(identity[:r],identity[-r:]),
                 (random_basis(d)[:r], random_basis(d)[:r])]:
        first = traceless @ np.kron(np.eye(r), f)
        second = traceless @ np.kron(np.eye(r), g)
        compressed = first @ adjoint(second)
        rank = np.linalg.matrix_rank(compressed, tol=1e-9)
        assert rank >= 2
        cross = first @ channel @ adjoint(second)
        assert np.linalg.matrix_rank(cross,tol=1e-10) >= 1
        counts['binary_cross_obstruction'] += 1


def design():
    # Four mutually unbiased bases in C^3. This reproduces the unread map.
    omega = np.exp(2j*np.pi/3)
    rays = list(np.eye(3))
    for a, b in itertools.product(range(3), repeat=2):
        rays.append(np.array([omega**(a*j*j+b*j) for j in range(3)])/np.sqrt(3))
    return np.array([kraus(projector(q), .5)/np.sqrt(12) for q in rays])


def compare_raw():
    chi = np.sqrt([3.,2.,6.])/np.sqrt(11)
    code = np.linalg.eigh(np.eye(3)-outer(chi))[1][:,1:]
    steps = design()
    single = np.eye(3)[None,:,:]
    out = []
    for m in (1,2,3):
        single = np.einsum('aij,bjk->abik', steps, single).reshape(-1,3,3)
        full, p = verify_flag(single,np.eye(3),(.875)**m,True)
        _, p_code = verify_flag(single,code,(.875)**m,True)
        local = np.ones(len(single))/np.sqrt(len(single))
        op = np.einsum('j,jmn->mn', local, single)
        check('local_scalar', op, (8/9)**(m/2)*np.eye(3))
        check('flag_overlap', abs(np.vdot(full,local))**2, (8/9)**m/p)
        check('word_span', np.linalg.matrix_rank(single.reshape(len(single),9)),9)
        out.append(dict(depth=m,words=len(single),full=p,code=p_code,local=(8/9)**m))
    return out


def dimension_control():
    # d=4, r=2. Allocate traceless noise to the opposite output block.
    d, r, a = 4, 2, .5
    b = (1-a)/d
    e, f = np.eye(d)[:,:r],np.eye(d)[:,r:]
    i, j = outer(e.T.reshape(-1)),outer(f.T.reshape(-1))
    left, right = np.kron(np.eye(r),outer_matrix(e)),np.kron(np.eye(r),outer_matrix(f))
    zero = (a+b/r)*i + b*(right-j/r)
    one = b*j/r + b*(left-i/r)
    check('split_choi',zero+one,a*i+b*np.eye(d*r))
    for block,decoder,weight in [(zero,e,a+b/r),(one,f,b/r)]:
        assert np.linalg.eigvalsh(block).min()>-1e-10
        op = np.kron(np.eye(r),adjoint(decoder))
        check('two_recoverable', op@block@adjoint(op),weight*outer(np.eye(r).reshape(-1)))
    return a+2*b/r


def outer_matrix(a):
    return a@adjoint(a)


def access_threshold():
    d, r, lam = 3, 2, 7/8
    mixed = np.eye(d*r)/(d*r)
    phi = outer(np.eye(d)[:,:r].T.reshape(-1))/r
    def state(c):
        return c*phi+(1-c)*mixed
    p0 = lam+(1-lam)/9
    out = {}
    for m in (10,11,12,20):
        a = lam**m
        for k in range(m+1):
            yes = p0**k*state(lam**(m-k))
            no = state(a)-yes
            check('conditional_mass',np.trace(yes),p0**k)
            assert np.linalg.eigvalsh(no).min()>-1e-10
            check('local_bit_entanglement', negativity(yes,r,d),
                  p0**k*max(0,(4*lam**(m-k)-1)/6))
            check('other_results_ppt',negativity(no,r,d),0)
        out[m] = dict(unread=a, one_local_accepted=lam**(m-1),
            one_local_flag_negativity=negativity(p0*state(lam**(m-1)),r,d),
            all_scalar=p0**m, collective_full=a+(1-a)/9, collective_code=a+(1-a)/6)
    return out


for d in range(2,6):
    for r in range(d//2+1,d+1):
        for eta,m in itertools.product([.25,.5,.75],[1,2,3,11,20]):
            a=coefficient(d,eta)**m
            embedding=random_basis(d)[:,:r]
            verify_flag(compact(d,a),embedding,a)
            verify_cross_block(d,r,a,embedding)
            counts['compact_cases']+=1
raw = compare_raw()
boundary = dimension_control()
focus = access_threshold()
print(json.dumps(dict(raw=raw,focus=focus,dimension_boundary=boundary,
                      counts=dict(counts),max_error=max(errors.values()),pins=PINS),
                 indent=2,sort_keys=True))
