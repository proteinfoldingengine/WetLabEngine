"""Resource controls across an unobserved weak call. Run last, by itself."""
import contextlib
import io
import json
from collections import Counter
import numpy as np

# Reuse exactly the endpoint frame. Import also replays its assertions.
with contextlib.redirect_stdout(io.StringIO()):
    from endpoints import adjoint, frame, hermitian, scales

counts = Counter()
rng = np.random.default_rng(361284)
errors = []


def close(name, got, expected):
    err = float(np.linalg.norm(got-expected))
    assert err < 1e-9, (name, err)
    counts[name] += 1
    errors.append(err)


def pt(x, n):
    return x.reshape(n,n,n,n).transpose(2,1,0,3).reshape(n*n,n*n)


def smallest(x):
    return float(np.linalg.eigvalsh(x)[0])


def test(d, eta, a):
    n = d*d
    lam = 1-(np.sqrt(1+(d-1)*eta)-np.sqrt(1-eta))**2/(d+1)
    endpoint, rows, norms = frame(d,lam)
    effect = adjoint(rows)@rows
    vec = np.eye(d).reshape(-1)
    pure = np.outer(vec,vec)/d
    f = hermitian(d)
    u = np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    rep = np.einsum('iab,jab->ij',f.conj(),u@f@adjoint(u))
    both = np.kron(rep,rep)
    close('common_rotation',both@effect@adjoint(both),effect)
    # Independent Haar averages are scalar on each product of irreducibles.
    scalar = np.zeros(n)
    scalar[0] = 1.
    weights = np.zeros(n*n)
    for left in (scalar,1-scalar):
        for right in (scalar,1-scalar):
            mask = np.kron(left,right)
            weights += mask*(mask@np.diag(effect).real)/mask.sum()
    close('trace',weights.sum(),float(n))
    assert weights.min() >= -1e-12 and weights.max() <= 1+1e-12
    pt_min = smallest(pt(effect,n))
    assert pt_min < -1e-9
    counts['nonpositive_partial_transpose_effect'] += 1
    middle = np.sqrt(scales(d,a))[:,None,None]*f
    paths = np.einsum('jab,kbc,icl->jikal',endpoint,middle,endpoint,
                      optimize=True).reshape(n*n,-1)
    def bell(x):
        kraus = x.reshape(-1,n)
        return kraus.T@kraus.conj()/d
    prob = np.sum(scales(d,a)/norms)
    original = bell(rows@paths)
    close('identity_for_all_inputs',original,prob*pure)
    close('full_entanglement',smallest(pt(original/prob,d)),-1/d)
    averaged = bell(np.sqrt(weights)[:,None]*paths)
    p_avg = np.trace(averaged).real
    amin = smallest(averaged/p_avg)
    ppt = smallest(pt(averaged/p_avg,d))
    assert amin > 1e-10 and p_avg > 0
    counts['averaged_full_rank'] += 1
    if a == 0:
        assert ppt >= -1e-10
        counts['averaged_replacement_ppt'] += 1
        close('averaged_replacement_mixed',averaged/p_avg,np.eye(n)/n)
    return dict(success=float(prob),effect_pt_minimum=pt_min,
                averaged_weight=float(p_avg),averaged_pt_minimum=ppt,
                averaged_choi_minimum=amin)


for d in (2,3,4,5):
    for eta in (.25,.5,.75):
        v = test(d,eta,0.)
        if d == 3 and eta == .5:
            reference = v
qutrit = test(3,.5,(7/8)**9)
print(json.dumps(dict(counts=dict(counts),max_error=max(errors),
                      qutrit_replacement=reference,qutrit_depth_11=qutrit),
                 sort_keys=True,indent=2))
