"""Nested qutrit holonomy closures and exact finite-capacity accounting."""
from __future__ import annotations
import math
import numpy as np

TOL = 1e-12


def proj(v):
    v = np.asarray(v, complex); v /= np.linalg.norm(v)
    return np.outer(v, v.conj())


def _invsqrt(a):
    w, u = np.linalg.eigh((a + a.conj().T) / 2)
    if np.min(w) <= TOL: raise ValueError("nonpositive metric")
    return u @ np.diag(w ** -0.5) @ u.conj().T


def rotation(p, q):
    i = np.eye(len(p), dtype=complex)
    return (q @ p + (i-q) @ (i-p)) @ _invsqrt(i - (p-q) @ (p-q))


def triad(d, cycle):
    if d < 3 or d % 2 == 0 or 2*cycle+2 >= d: raise ValueError("bad ladder index")
    e = np.eye(d, dtype=complex); a, b = 2*cycle+1, 2*cycle+2
    ns = [e[:,0], (e[:,0]+e[:,a])/math.sqrt(2),
          (e[:,0]+e[:,a]+e[:,b])/math.sqrt(3)]
    return [np.eye(d)-proj(n) for n in ns]


def holonomy(d, cycle):
    ps = triad(d, cycle); h = np.eye(d, dtype=complex)
    for j, p in enumerate(ps): h = rotation(p, ps[(j+1)%3]) @ h
    return h


def commutant_dim(mats, tol=1e-9):
    d = len(mats[0]); i = np.eye(d); rows = []
    for a in mats: rows.append(np.kron(a.T, i) - np.kron(i, a))
    return int(d*d - np.linalg.matrix_rank(np.vstack(rows), tol))


def profile(d, completed):
    active = d - 2*completed
    if active < 1: raise ValueError("too many closures")
    return {"active": active, "scalars": 2*completed,
            "algebra": active*active + 2*completed, "center": 1+2*completed}


def residual(d, completed):
    r = np.zeros(d); r[0] = 1; r[2*completed+1:] = 1
    return np.diag(r.astype(complex))


def eig_projectors(v, tol=1e-9):
    w, u = np.linalg.eig(v); used = np.zeros(len(w), bool); out = []
    for j, value in enumerate(w):
        if used[j]: continue
        ids = [k for k, x in enumerate(w) if not used[k] and abs(x-value) < tol]
        used[ids] = True; q, _ = np.linalg.qr(u[:,ids]); out.append(q @ q.conj().T)
    return out


def pinch(v, x):
    return sum(r @ x @ r for r in eig_projectors(v))


def continuation_weights(d):
    n = (d-1)//2; rho = (np.eye(d)-proj(np.eye(d)[:,0]))/(d-1)
    conditional, cumulative, running = [], [], 1.0
    for j in range(1, n+1):
        r = residual(d, j); q = float(np.trace(r @ rho).real); conditional.append(q)
        if q <= TOL: cumulative.append(0.0); break
        rho = r @ rho @ r / q; running *= q; cumulative.append(running)
    return conditional, cumulative


def max_closures(d): return (d-1)//2

def min_dimension(records, keep_qutrit=True): return 2*records + (3 if keep_qutrit else 1)
