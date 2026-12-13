"""Trace the two surviving PR 348 loss labels through the single PR 358 event."""
import contextlib
import hashlib
import io
import json
import sys
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parents[1]
custody = root / "defect_custody_transport"
raw = (custody/"predictive_consumer.py").read_bytes()
assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == "9ecbd92ccde7c8e60b245d5939551ed02e384ae0"
sys.path.insert(0,str(custody))
import predictive_consumer as consumer
sys.path.insert(0,str(root/"joint_opening_continuation"))
with contextlib.redirect_stdout(io.StringIO()):
    import paired as stock

errors = []


def check(actual, expected):
    error = float(np.linalg.norm(actual-expected))
    assert error < 1e-10, error
    errors.append(error)


def adjoint(matrix):
    return matrix.conj().T


def distance(first, second):
    return float(np.abs(np.linalg.eigvalsh(first-second)).sum()/2)


eye = np.eye(3,dtype=complex)
anchor, x, u = eye
p0,p1,p2 = consumer.active_event_projectors()
logical = eye[:,1:]
rays = np.array([(anchor+x)/np.sqrt(2),(anchor+x+u)/np.sqrt(3),anchor])
losses = np.stack([(eye-p1)@logical,(eye-p2)@p1@logical,(eye-p0)@p2@p1@logical])
rows = np.einsum("ki,kij->kj",rays.conj(),losses)
h = adjoint(rows)@rows
eigen, vecs = np.linalg.eigh(h)
encoding = rows @ ((vecs/np.sqrt(eigen))@adjoint(vecs))
raw_blocks = np.einsum("ki,kj->kij",rays,encoding)
settled_blocks = np.einsum("i,kj->kij",anchor,encoding)
# The transported blocks are the exact canonical-transport identity proved in PR 348.
check((raw_blocks.reshape(9,2)).conj().T@raw_blocks.reshape(9,2),np.eye(2))
check(encoding@adjoint(encoding),eye-stock.pr(np.sqrt([3,2,6])/np.sqrt(11)))
target = np.zeros((3,3),complex)
target[1:,1:] = np.array([[9,-np.sqrt(12)],[-np.sqrt(12),5]])/14
overlap = 1/np.sqrt(3)
source_covariance = target[1:,1:].copy()
source_covariance[0,1] /= overlap
source_covariance[1,0] /= overlap
inverse = np.linalg.inv(encoding[1:])
altered = inverse@source_covariance@adjoint(inverse)
altered /= np.trace(altered)
assert np.linalg.eigvalsh(altered).min()>0
basis = stock.writer(.5)
output = {}


def run(blocks, prior, name):
    joint = (np.kron(p0,eye)@blocks.reshape(9,2))
    joint = joint@prior@adjoint(joint)
    p = np.trace(joint).real
    selected = joint/p
    initial = np.einsum("aibi->ab",selected.reshape(3,3,3,3))
    old = np.einsum("aiaj->ij",selected.reshape(3,3,3,3))

    def weak(q):
        selector = 3*np.kron(stock.pr(stock.token(q)),eye)@basis
        operation = np.kron(selector,eye)
        after = operation@selected@adjoint(operation)
        d,_,pair = stock.pair(initial,q,.5,basis)
        factors = after.reshape(27,3,27,3)
        check(np.einsum("aibi->ab",factors),d*pair)
        return d,np.einsum("aiaj->ij",factors)/d

    dx,old_x = weak(x)
    dz,old_z = weak(anchor)
    df,old_f = weak((x+anchor)/np.sqrt(2))
    check(df*old_f,(dx*old_x+dz*old_z)/2)
    check(old_z,old)
    # Strictly positive selective effects bound every pre-existing receiver state.
    eigen_old, vectors_old = np.linalg.eigh(old)
    occupied = vectors_old[:,eigen_old>1e-10]
    for weight, posterior in ((dx,old_x),(dz,old_z),(df,old_f)):
        assert np.linalg.eigvalsh(weight*posterior-.5*old).min()>-1e-10
        assert np.linalg.eigvalsh(2*old-weight*posterior).min()>-1e-10
        e, v = np.linalg.eigh(posterior)
        after_support = v[:,e>1e-10]
        check(after_support@adjoint(after_support),occupied@adjoint(occupied))
        for target_operation in (p0,p1,p2):
            assert np.linalg.matrix_rank(target_operation@occupied,tol=1e-10) == np.linalg.matrix_rank(target_operation@after_support,tol=1e-10)
    closure = consumer.full_qutrit_closure_amplitude()
    closure_weights = [float(np.trace(closure@state@adjoint(closure)).real) for state in (old,old_f)]
    readings = consumer.event_readings(old_f)
    previous = consumer.event_readings(old)
    output[name] = dict(preparation_weight=float(p),prior_distance=distance(initial,target),
                        old_carrier_shift=distance(old_f,old),
                        actual_closure_weights=closure_weights,
                        original_readings_before=previous.tolist(),
                        original_readings_after=readings.tolist())
    return p, initial


p, initial = run(settled_blocks,np.eye(2)/2,"settled_original")
check(p,7/11)
check(initial,target)
check(output["settled_original"]["old_carrier_shift"],0)
p, initial = run(raw_blocks,np.eye(2)/2,"before_transport_original")
check(p,7/11)
check(distance(initial,target),np.sqrt(12)*(1-overlap)/14)
p, initial = run(raw_blocks,altered,"before_transport_altered")
check(p,7/(15-4*np.sqrt(3)))
check(initial,target)
check(output["before_transport_original"]["old_carrier_shift"],9*np.sqrt(6)/154)
check(output["before_transport_original"]["original_readings_before"][0],3/7)
check(output["before_transport_original"]["original_readings_after"][0],6/11)
assert output["before_transport_altered"]["old_carrier_shift"]>.1
print(json.dumps(dict(cases=output,comparisons=len(errors),max_residual=max(errors),
                      altered_input_eigenvalues=np.linalg.eigvalsh(altered).tolist()),
                 indent=2,sort_keys=True))
