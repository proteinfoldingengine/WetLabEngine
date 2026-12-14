"""Pointer-conditioned carrier purity from the full stopped-writer input x."""
import contextlib
import io
import json
import sys
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/"repeated_quiet_receiver"))
with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as run

m = run.m
z,x,u = m.eye
y = (z+x)/np.sqrt(2)
writer = np.vstack(m.legs)
errors = []

def check(a,b):
    error = float(np.linalg.norm(np.asarray(a)-b))
    assert error < 1e-10, error
    errors.append(error)

def reduced(vector, derivative=None):
    amplitudes = vector.reshape(-1,3)
    if derivative is None:
        return amplitudes.T @ amplitudes.conj()
    delta = derivative.reshape(-1,3)
    term = delta.T @ amplitudes.conj()
    return term + term.conj().T

def purity(state):
    return float(np.trace(state@state).real)

live = writer @ x
check(reduced(live), .5*m.proj(y)+.25*m.proj(z)+.25*m.proj(x))
joint_writer = np.vstack(run.legs)
target = np.vstack([run.unitary@k if j in (0,3) else k for j,k in enumerate(run.legs)])
rows = {}
for name,p in zip(("z","x","u"),m.eye):
    end = run.unitary @ np.kron(p,z)
    ray = np.kron(p[None,:].conj(),m.eye) @ end
    theta = float(np.arctan2(np.vdot(x,ray).real,np.vdot(z,ray).real))
    check(ray, np.cos(theta)*z+np.sin(theta)*x)
    expected = .5*m.proj(y)+.25*m.proj(x)+.25*m.proj(ray)
    check(reduced(target@np.kron(p,x)), expected)
    delta = .25*theta*(np.outer(x,z)+np.outer(z,x))
    slope = float(2*np.trace(reduced(live)@delta).real)
    check(slope,theta/4)
    rows[name] = dict(angle=theta,endpoint_purity=purity(expected),initial_slope=slope)
check(rows["u"]["endpoint_purity"]-rows["z"]["endpoint_purity"],1/16)

# Arbitrary old-pointer mixing and spare-level couplings are allowed.
rng = np.random.default_rng(771)
def hermitian(n):
    a = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (a+a.conj().T)/2

for _ in range(6):
    # Factor order R,O,C. R-C term bypasses O.
    rc = hermitian(15).reshape(5,3,5,3)
    h = np.einsum("acij,bd->abcdij",rc,np.eye(3)).transpose(0,1,2,4,3,5).reshape(45,45)
    h += np.kron(hermitian(15),m.eye)+np.kron(np.eye(5),hermitian(9))
    slopes = []
    for p in m.eye:
        initial = joint_writer @ np.kron(p,x)
        slopes.append(2*np.trace(reduced(initial)@reduced(initial,-1j*h@initial)).real)
    check(slopes,np.full(3,slopes[0]))
print(json.dumps(dict(sectors=rows,checks=len(errors),max_residual=max(errors),
    endpoint_action_lower_bound=1/16),indent=2))
