"""Run from a checkout containing the frozen stopped_record_correction siblings."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "stopped_record_correction"))
with contextlib.redirect_stdout(io.StringIO()):
    import record_correction as original

def adj(x):
    return x.conj().T

def projector(x):
    return np.outer(x, x.conj())

errors = []
def check(actual, expected):
    error = float(np.linalg.norm(np.asarray(actual) - expected))
    assert error < 1e-10, error
    errors.append(error)

z, x = original.z, original.x
r = original.record
s, v = (original.writer @ state for state in (z, x))
A = np.kron((r[1]-r[3])/np.sqrt(2), z)
B = np.kron((r[1]+r[4])/np.sqrt(2), x)
D = np.kron((r[1]+r[3])/np.sqrt(2), z)
F = np.kron(r[4], z)
basis = np.column_stack([A,D,F,B])
L = basis[:,:3] @ adj(basis[:,:3])
ident = np.eye(len(v))
c = 1/np.sqrt(2)
check(v, c*(A+B))
check(s, np.kron(r[0],z))
check(original.rotate @ v, A)
check(np.linalg.norm(L @ original.rotate @ A)**2, .5)
rng = np.random.default_rng(402)
def unitary_extension(inputs, outputs, phase):
    src = adj(basis) @ np.column_stack(inputs)
    dst = adj(basis) @ np.column_stack(outputs)
    check(adj(src) @ src, adj(dst) @ dst)
    def complement(matrix):
        return adj(np.linalg.svd(adj(matrix), full_matrices=True)[2])[:,-1]
    reduced = dst @ np.linalg.pinv(src) + phase*np.outer(complement(dst), complement(src).conj())
    U = ident + basis @ (reduced-np.eye(4)) @ adj(basis)
    check(adj(U) @ U, ident)
    check(U @ s,s)
    check(U @ np.kron(r[2:3].T,np.eye(3)), np.kron(r[2:3].T,np.eye(3)))
    return U

for nonorthogonal in [False,True]:
    for trial in range(32):
        frame = rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        d,f = (np.column_stack([D,F]) @ np.linalg.qr(frame)[0]).T
        one,two,three = (d,f,A)
        if nonorthogonal:
            one = A
            two = c*(one+d)
            three = c*(two+f)
        U = unitary_extension([v,one,two],[one,two,three],np.exp(2j*np.pi*rng.random()))
        current = v
        for target in (one,two,three):
            current = U @ current
            check(current,target)
            check(L @ current,current)
        check(np.linalg.norm(L @ U @ current)**2,.5)

U = unitary_extension([v,D,F],[D,F,A],1.)
keep = ident-projector(B)
jump = np.outer(D,B.conj())
def simulate(legs, expected_phase):
    check(sum(adj(k) @ k for k in legs), ident)
    def advance(rho):
        return sum(k @ rho @ adj(k) for k in legs)
    carrier = projector(v)
    cross = np.outer(v,s.conj())
    plus = projector(c*(v+s))
    minus = projector(c*(v-s))
    for j in range(1,25):
        carrier,cross,plus,minus = map(advance,(carrier,cross,plus,minus))
        check(np.trace(L @ carrier),1)
        norm = np.linalg.norm(cross @ s)
        check(norm, expected_phase(j))
        check(np.sum(np.abs(np.linalg.eigvalsh(plus-minus)))/2,norm)
        if legs[0] is shifted[0] and j<=3:
            target = (D,F,A)[j-1]
            # All four logical matrix units determine the channel with any reference.
            check(cross, np.outer(target,s.conj()))
            check(carrier,projector(target))
            check(advance(projector(s)),projector(s))
shifted = [keep @ U,jump @ U]
simulate(shifted,lambda j:c**((j-1)//3))
simulate([keep,np.outer(A,B.conj())],lambda j:c)
print(json.dumps(dict(checks=len(errors),max_residual=max(errors),
    unitary_completions=64, nonorthogonal_completions=32, exact_consecutive_calls=3,
    fourth_anchored_coherent_weight=0.5, permanent_contrast_sharp=c,
    stock_second_anchored_weight=0.5, dissipative_calls_per_control=24),indent=2))
