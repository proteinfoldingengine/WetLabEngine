"""A single symmetric unitary splits recovery by the phase of the holder relation.
Run with assertions, NumPy, and sibling kl_correction_reference_reuse.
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
U, ready, M, S, I, G, ket, same, move, effect = (
    src[k] for k in ("U", "ready", "M", "S", "I", "G", "ket", "same", "available_move", "effect"))
pairs = [((3, 1), (1, 3)), ((3, 2), (2, 3))]
DA, DB = [np.eye(9)[:, [S.index(s) for s in code]] for code in pairs]
Dplus, Dminus = (DA + DB) / np.sqrt(2), (DA - DB) / np.sqrt(2)
v = Dminus.sum(axis=1, keepdims=True) / np.sqrt(2)
blank, occ = np.eye(3)[:, :1], np.eye(3)[:, 1:]
P = np.kron(Dminus, blank)
Z = np.kron(v, occ)
same(P.T @ Z, 0)
same(P.T @ P, np.eye(2))
same(Z.T @ Z, np.eye(2))
same(P.T @ M, 0)
same(Z.T @ M, 0)
# One supplied matrix, used throughout.
L = (I - (P - Z) @ (P - Z).T) @ U
same(L.T @ L, I)
same(L @ ready, M)
for g in G:
    same(L @ g, g @ L)
same(L @ P, U @ P)
same(L @ U @ P, Z)
same(L @ Z, P)
same(L @ L @ np.kron(Dplus, blank), np.kron(Dplus, blank))

def ideal(W):
    return np.einsum("ai,bj->abij", W, W.conj())

def flag(w):
    return np.einsum("ab,ij->abij", w @ w.T, np.eye(2))

def channels(W):
    X = W.reshape(9, 3, 2)
    c = np.einsum("ati,btj->abij", X, X.conj())
    t = np.einsum("ati,auj->tuij", X, X.conj())
    # Embed the nine charts into the two holder registers of dimension 4.
    chart = np.zeros((4, 4, 3, 2), dtype=complex)
    for s, amps in zip(S, X):
        a, b = [sum(2**k for k, mask in enumerate(s) if mask & bit) for bit in (1, 2)]
        chart[a, b] = amps
    ha, hb = [np.einsum("abti,cbtj->acij", Y, Y.conj())
              for Y in (chart, chart.swapaxes(0, 1))]
    return c, t, ha, hb

def branches(z):
    before = np.kron((DA + z * DB) / np.sqrt(2), blank)
    middle = L @ before
    expected = np.column_stack([(ket((1, 1), i) + z * ket((2, 2), i)) / np.sqrt(2)
                                for i in (1, 2)])
    same(middle, expected)
    return before, middle, L @ middle

baseline = [channels(W)[1:] for W in branches(1)[:2]]
def distance(X):
    return np.linalg.norm(X[:, :, 0, 0] - X[:, :, 1, 1], ord="nuc") / 2

print("phase/pi   chart D  tag D  holder A D  holder B D  joint D  withdrawal gap")
for fraction in (0, 1/3, 1/2, 2/3, 1, 3/2, 2):
    z = np.exp(1j * np.pi * fraction)
    a, b = (1 + z) / 2, (1 - z) / 2
    eta = abs(a)**2
    before, middle, after = branches(z)
    for W, base_channels in zip((before, middle), baseline):
        for x, y in zip(channels(W)[1:], base_channels):
            same(x, y)
    same(after, a * np.kron(Dplus, blank) + b * Z)
    same(after.conj().T @ after, np.eye(2))
    same(after.conj().T @ move @ after, np.eye(2))
    probs = after.conj().T @ effect @ after
    same(probs, np.diag([(1+eta)/2, (1-eta)/2]))
    c, t, ha, hb = channels(after)
    same(c, eta * ideal(Dplus) + (1-eta) * flag(v))
    same(t, eta * flag(blank) + (1-eta) * ideal(occ))
    local = np.eye(4)[:, 1:3]
    full = np.eye(4)[:, 3:]
    common = (flag(full) + (1-eta) * flag(local.sum(axis=1, keepdims=True)/np.sqrt(2))) / 2
    for h in (ha, hb):
        same(h, common + eta / 2 * ideal(local))
    ds = np.array([distance(X) for X in (c, t, ha, hb, ideal(after))])
    same(ds, [eta, 1-eta, eta/2, eta/2, 1])
    gap = (probs[0, 0] - probs[1, 1]).real
    print(f"{fraction:6.3f}      {ds[0]:.3f}   {ds[1]:.3f}     {ds[2]:.3f}       {ds[3]:.3f}      {ds[4]:.3f}       {gap:.3f}")
# Dephasing between AA and BB gives precisely the half split.
dephased = [channels(L @ L @ np.kron(d, blank)) for d in (DA, DB)]
for x, y, target in zip(*dephased, channels(branches(1j)[2])):
    same((x + y)/2, target)
print("All matrix units verified. Individual holder and tag inputs unchanged as phase varies.")
print("Every tested output permits a move. Dephasing gives the half split on both channels.")
print("PASS")
