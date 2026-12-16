"""A family of symmetric, reversible completions with arbitrary coherent return.
Requires the archived kl_correction_reference_reuse in the sibling directory.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy

import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
base = Path(__file__).resolve().parent
with redirect_stdout(StringIO()):
    src = runpy.run_path(str(base.parent / "kl_correction_reference_reuse" / "repeat.py"))
U, ready, M, S, I, G, ket, same, move = (
    src[k] for k in ("U", "ready", "M", "S", "I", "G", "ket", "same", "available_move"))
codes = [((3, 1), (1, 3)), ((3, 2), (2, 3))]
D = [np.eye(9)[:, [S.index(s) for s in code]] for code in codes]
v = [d.sum(axis=1, keepdims=True) / np.sqrt(2) for d in D]
zero, occ = np.eye(3)[:, :1], np.eye(3)[:, 1:]
P = np.hstack([np.kron(d, zero) for d in D])
Z = np.hstack([np.kron(w, occ) for w in reversed(v)])
same(P.T @ Z, 0)
same(P.T @ P, np.eye(4))
same(Z.T @ Z, np.eye(4))
same(P.T @ M, 0)
same(Z.T @ M, 0)

def ideal(W):
    return np.einsum("ai,bj->abij", W, W.conj())

def flag(w):
    return np.einsum("ab,ij->abij", w @ w.T, np.eye(2))

def entropy(rho):
    p = np.linalg.eigvalsh(rho)
    assert min(p) > -1.e-12
    same(sum(p), 1)
    p = p[p > 1.e-12]
    return -sum(p * np.log2(p))

def mutual_information(W):
    # Pure joint output for a maximally entangled logical input and reference.
    # I(R:C) = 1 + S(C) - S(T), with the opposite sign for I(R:T).
    C = np.einsum("ati,bti->ab", W, W.conj()) / 2
    T = np.einsum("ati,aui->tu", W, W.conj()) / 2
    delta = entropy(C) - entropy(T)
    return 1 + delta, 1 - delta

print("eta    chart D   tag D   joint D   any move   I(R:C)  I(R:T)")
for eta in np.linspace(0, 1, 5):
    c, s = np.sqrt(eta), np.sqrt(1 - eta)
    rotate = I + (c - 1) * (P @ P.T + Z @ Z.T) + s * (Z @ P.T - P @ Z.T)
    L = rotate @ U
    same(L.T @ L, I)
    same(L @ ready, M)
    for g in G:
        same(L @ g, g @ L)
    for j, d in enumerate(D):
        inds = slice(2*j, 2*j+2)
        Q = np.column_stack([ket((j+1, j+1), e) for e in (1, 2)])
        same(L @ P[:, inds], Q)
        A = L @ Q
        same(A, c * P[:, inds] + s * Z[:, inds])
        same(A.T @ A, np.eye(2))
        same(A.T @ move @ A, np.eye(2))
        W = A.reshape(9, 3, 2)
        C = np.einsum("ati,btj->abij", W, W.conj())
        T = np.einsum("ati,auj->tuij", W, W.conj())
        same(C, eta * ideal(d) + (1 - eta) * flag(v[1-j]))
        same(T, (1 - eta) * ideal(occ) + eta * flag(zero))
        ic, it = mutual_information(W)
        same(np.array([ic, it]), [2 * eta, 2 * (1 - eta)])
        dc, dt, dj = [np.linalg.norm(X[:, :, 0, 0] - X[:, :, 1, 1], ord="nuc") / 2
                      for X in (C, T, ideal(A))]
        same(np.array([dc, dt, dj]), [eta, 1-eta, 1])
    print(f"{eta:.2f}     {dc:.2f}     {dt:.2f}     {dj:.2f}       1.00      {ic:.2f}    {it:.2f}")
print("Both holder codes, all logical matrix units, both symmetries, all nine initial columns verified.")
print("PASS")
