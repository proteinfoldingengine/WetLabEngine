"""Exact correction of the compressed-POVM interpretation, plus writer linkage.

This is a retrospective finite calculation. No new physical access is implied.
"""
from pathlib import Path
from itertools import product
import hashlib
import json
import numpy as np
import sympy as s
import record_dilation as native

HERE = Path(__file__).resolve().parent
data = (HERE / 'record_dilation.py').read_bytes()
blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
assert blob == '2b722dc944b0c36361265fcdc6e37bc2d841067b', blob
I = s.eye(3)
u = s.ones(3, 1) / s.sqrt(3)
P = I - u * u.T
E = [I[:, j] * I[:, j].T for j in range(3)]
G = [P * e * P for e in E]
assert sum(G, s.zeros(3)) == P
assert all(g * g == s.Rational(2, 3) * g for g in G)
assert all(g.rank() == 1 for g in G)
commutators = []
for i, j in [(0, 1), (0, 2), (1, 2)]:
    comm = G[i] * G[j] - G[j] * G[i]
    assert s.trace(comm.T * comm) == s.Rational(2, 27)
    commutators.append('2/27')

# One joint eight-outcome POVM for all three binary coarse-grainings.
# Only the three one-hot bit strings have nonzero effects.
joint = {}
for bits in product((0, 1), repeat=3):
    joint[bits] = G[bits.index(1)] if sum(bits) == 1 else s.zeros(3)
assert sum(joint.values(), s.zeros(3)) == P
for j in range(3):
    assert sum((g for bits, g in joint.items() if bits[j]), s.zeros(3)) == G[j]
    assert sum((g for bits, g in joint.items() if not bits[j]), s.zeros(3)) == P-G[j]
linear_rank = s.Matrix.hstack(*(g.reshape(9, 1) for g in G)).rank()
algebra_rank = s.Matrix.hstack(*(g.reshape(9, 1) for g in [P, G[0], G[1], G[0]*G[1]])).rank()
assert linear_rank == 3 and algebra_rank == 4

# Link the exact writer to the actual frozen writer module, not a new isometry.
V = s.zeros(9, 3)
for j in range(3):
    for i in range(3):
        if i != j:
            V[3*i+j, j] = 1/s.sqrt(2)
actual = native.isometry_from_kraus(native.coordinate_plane_instrument())
writer_error = float(np.max(np.abs(actual - np.array(V.evalf(), dtype=complex))))
assert writer_error < 1e-14
result = {
    'source_blob_sha_verified': blob,
    'joint_binary_measurements': 3,
    'joint_parent_outcomes_including_zero_effects': 8,
    'nonzero_parent_outcomes': 3,
    'pair_commutator_frobenius_squared': commutators,
    'effect_linear_span_dimension': linear_rank,
    'generated_complex_algebra_dimension': algebra_rank,
    'joint_measurability_parent_checked': True,
    'original_writer_matrix_max_absolute_error': writer_error,
    'all_assertions_passed': True,
}
(HERE/'compression_results.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
