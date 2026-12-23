"""Stress tests for bound.md. Python 3 + NumPy. Run with assertions enabled."""
import json
from fractions import Fraction as F
from math import sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
rng = np.random.default_rng(4922)
tol = 1e-10


def td(x):
    return np.abs(np.linalg.eigvalsh(x)).sum()/2


def pure(p):
    return np.outer(p, p.conj())


def state(n):
    p = rng.standard_normal(n) + 1j*rng.standard_normal(n)
    return p/np.linalg.norm(p)


def minimum(e):
    return max(0, 2*max(0, 1-2*e)**2-1)


def event(x, labels, bit):
    # The two orthogonal output blocks already contain their flags.
    b = (labels >> bit) & 1
    return x*(b[:, None] == b)


def balanced(i, j, d):
    x, y = [np.pad(state(d), (k*d, (3-k)*d)) for k in (i, j)]
    return (pure((x+y)/sqrt(2)), pure((x-y)/sqrt(2)))


assert minimum(F(1, 20)) == F(31, 50) and minimum(F(1, 10)) == F(7, 25)
n = m = 0
for rank in (1, 2, 3):
    for ref in (1, 2):
        d = rank*ref
        lab = np.repeat(np.arange(4), d)
        for e in (0, .01, .05, .1, (1-1/sqrt(2))/2, .17, .25, .5, 1):
            c = max(1-2*e, sqrt(.5))
            s = sqrt(1-c*c)
            u = np.array([[c, s], [1, 0], [1, 0], [c, -s]])[lab]
            g = u@u.T
            assert np.min(np.linalg.eigvalsh(g)) >= -tol
            for _ in range(16):
                p, q = balanced(0, 3, d)
                assert abs(td(g*(p-q))-minimum(e)) < tol
                a = pure(state(4*d))
                assert np.max(np.abs(a.diagonal()-(g*a).diagonal())) < tol
                for bit in (0, 1):
                    assert td(event(g*a-a, lab, bit)) <= e+tol
                    w, _ = balanced(0, 2 >> bit, d)
                    assert abs(td(event(g*w-w, lab, bit))-(1-c)/2) < tol
                    assert td(event(p-q, lab, bit)) < tol
                    n += 1
                m += 1

# Arbitrary leakage. A lower estimate on the all-input error from just
# eight states suffices for this proof. Also check the phase cancellation
# and reverse transition separately, even when the lower bound is zero.
lab = np.arange(4)
positive = 0
for trial in range(1000):
    init = np.kron(np.eye(4), np.array([[1], [0], [0]]))
    raw = rng.normal(size=(12, 4)) + 1j*rng.normal(size=(12, 4))
    v, r = np.linalg.qr(init + rng.uniform(.0001, .5)**2*raw)
    v = v*(r.diagonal()/abs(r.diagonal()))
    assert np.allclose(v.conj().T@v, np.eye(4))
    u = v.reshape(4, 3, 4)
    b = u.transpose(0, 2, 1)

    def chan(x):
        return np.einsum('ika,ab,jkb->ij', u, x, u.conj())

    eps = 0
    for i, j, bit in ((0, 1, 1), (1, 3, 0)):
        avg = 0
        for phase in (1, 1j, -1, -1j):
            w = pure((np.eye(4)[i]+phase*np.eye(4)[j])/sqrt(2))
            out = event(chan(w), lab, bit)
            eps = max(eps, td(out-w))
            avg += 2*(out[j, i]*phase.conjugate()).real/4
        assert abs(avg - np.vdot(b[i, i], b[j, j]).real) < tol
        assert avg >= 1-2*eps-tol
    delta = np.eye(4)[[3, 1, 2, 0]]-np.diag([0, 1, 1, 0])
    z = chan(delta)
    measured = (z[0, 3]+z[3, 0]).real
    diag, rev = b[0, 0]+b[3, 3], b[0, 3]+b[3, 0]
    exact = np.linalg.norm(diag)**2+np.linalg.norm(rev)**2
    exact -= sum(np.linalg.norm(b[i, j])**2 for i in (0, 3) for j in (0, 3))
    assert abs(measured-exact) < tol and 2*td(z) >= measured-tol
    assert measured >= 4*max(0, 1-2*eps)**2-2-tol
    assert td(z) >= minimum(eps)-tol
    positive += int(minimum(eps) > tol)
assert positive > 100
print(json.dumps(dict(seed=4922, tolerance=tol, witness_pairs=m, flagged_tests=n,
                      exact_examples=["1/20 -> 31/50", "1/10 -> 7/25"],
                      sector_ranks=[1, 2, 3], reference_dims=[1, 2],
                      leaky_isometries=trial+1, phase_inputs=8*(trial+1),
                      positive_lower_bounds=positive), indent=2))
