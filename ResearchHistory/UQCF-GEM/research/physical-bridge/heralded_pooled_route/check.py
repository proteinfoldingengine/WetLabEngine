"""Optimal heralded tag-free routing on the original z pointer sector."""
import contextlib
import io
import json
import sys
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "repeated_quiet_receiver"))
with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as run

m = run.m
z, x, u = m.eye
y = (z+x)/np.sqrt(2)
v = (z-x)/np.sqrt(2)
P = m.p0
errors = []


def check(actual, expected):
    error = float(np.linalg.norm(np.asarray(actual)-expected))
    assert error < 1e-10, error
    errors.append(error)


check(run.unitary @ np.kron(z,z), np.kron(z,v))
check(m.legs[1], np.outer(y,x.conj())/np.sqrt(2))
check(np.linalg.matrix_rank(m.legs[4]), 2)
check(P @ m.legs[4], m.legs[4])
T = np.outer(z-x,z.conj()) + 2*P
eigen, frame = np.linalg.eigh(T.conj().T @ T)
check(eigen, [3-np.sqrt(5),4,3+np.sqrt(5)])
w = 1/eigen[-1]
F = np.sqrt(w)*T
check(F @ z, np.sqrt(2*w)*v)
check(F @ y, np.sqrt(w)*y)
check(F @ P, 2*np.sqrt(w)*P)
check(np.linalg.eigvalsh(np.eye(3)-F.conj().T @ F)[0],0)

# Isolate the two commuting positive factors using native weak-ray densities.
singular = np.sqrt(eigen)
polar = T @ frame @ np.diag(1/singular) @ frame.conj().T
ops = []
etas = []
for j in (1,2):
    ratio2 = eigen[j]/eigen[0]
    eta = (ratio2-1)/(ratio2+2)
    ops.append(m.stock.W.kraus(m.proj(frame[:,j]),eta))
    etas.append(float(eta))
check(polar.conj().T @ polar,np.eye(3))
scale = np.sqrt(w)*singular[0]/np.sqrt((1-etas[0])*(1-etas[1]))
for a,b in (ops,ops[::-1]):
    check(scale*polar @ a @ b,F)
anchor_embedding = np.kron(m.eye,z[:,None])
returned_anchor = anchor_embedding.conj().T @ run.unitary @ anchor_embedding
check(np.abs(np.diag(returned_anchor))**2,[1/2,1/3,1])
order_gap = np.linalg.norm(scale*ops[0] @ ops[1] @ polar-F)
assert order_gap > .01
ranks = [int(np.linalg.matrix_rank(k)) for k in m.legs]
assert max(ranks)<3
print(json.dumps(dict(checks=len(errors), maximum_residual=max(errors),
    ready_success=2*w, tag1_success=w, tag4_success=4*w,
    eigenvalues=eigen.tolist(), stopped_leg_ranks=ranks,
    polar_first_matrix_gap=float(order_gap),weak_strengths=etas),indent=2))
