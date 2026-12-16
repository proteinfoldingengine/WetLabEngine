"""Audit the chart/tag direction of signalling in three archived completions.
Run from any directory with kl_correction_reference_reuse as a sibling.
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
U, hide, minimal, ready, M, S, I, G, ket, same = (
    src[k] for k in ("U", "hide", "minimal", "ready", "M", "S", "I", "G", "ket", "same"))
code = [(1, 1), (3, 1), (1, 3)]
C = np.eye(9)[:, [S.index(s) for s in code]]
P = np.column_stack([ket(s, 0) for s in code])
Q = np.column_stack([ket((1, 1), i) for i in range(3)])
AA = np.outer(C[:, 0], C[:, 0])
v = (C[:, 1] + C[:, 2]) / np.sqrt(2)
VV = np.outer(v, v)

def channel(W, receiver):
    # Output matrix indices first, input matrix-unit indices last.
    V = W.reshape(9, 3, 3)
    expr = "ati,btj->abij" if receiver == "chart" else "ati,auj->tuij"
    return np.einsum(expr, V, V.conj())

def pure_channel(V):
    return np.einsum("ai,bj->abij", V, V.conj())

for label, L in (("stock", U), ("hidden", hide), ("minimum mean exit", minimal)):
    same(L.conj().T @ L, I)
    same(L @ ready, M)
    for g in G:
        same(L @ g, g @ L)
    same(L @ P, Q)
    same(channel(L @ P, "tag"), pure_channel(np.eye(3)))
    same(L.conj().T @ Q @ Q.T @ L, P @ P.T)
    R = channel(L @ Q, "chart")
    same(np.einsum("ba,abij->ij", AA, R), np.diag([1, 0, 0]))
    if L is U:
        same(R, pure_channel(C))
    if L is hide:
        target = np.zeros_like(R)
        target[:, :, 0, 0] = AA
        target[:, :, 1, 1] = target[:, :, 2, 2] = VV
        same(R, target)
    distance = np.linalg.norm(R[:, :, 1, 1] - R[:, :, 2, 2], ord="nuc") / 2
    print(f"{label} | forward qutrit exact | reverse blank bit exact | reverse x,y distance {distance:.6f}")
print("All nine input matrix units checked per channel.")
print("Stock reverse on AA transfers a qutrit. Hidden reverse on AA measures only blank vs occupied.")
print("PASS")
